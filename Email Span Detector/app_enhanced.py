import os
import joblib
import base64
import pickle
import pandas as pd
import time
import json
import re
import imaplib
import email
from email.header import decode_header
from flask import Flask, render_template, redirect, url_for, request, jsonify, Response, session
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management

# Load trained model
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Load spam dataset
spam_dataset = pd.read_csv("spam_dataset.csv")
spam_keywords = {}
for _, row in spam_dataset.iterrows():
    spam_keywords[row['keyword'].lower()] = {
        'weight': row['weight'],
        'category': row['category'],
        'description': row['description']
    }

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

# Store user credentials in session
def get_imap_connection(email_address, password):
    """Connect to Gmail via IMAP"""
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(email_address, password)
        return mail
    except Exception as e:
        error_msg = str(e)
        
        # Detect specific error types and provide helpful guidance
        if "[ALERT] Application-specific password required" in error_msg or "Application-specific password" in error_msg:
            raise Exception("❌ App Password Required! You must use a 16-character app password, not your regular Gmail password. Go to https://myaccount.google.com/security → App passwords to generate one.")
        elif "IMAP" in error_msg and "disabled" in error_msg.lower():
            raise Exception("❌ IMAP Access Disabled! Enable IMAP in Gmail Settings → Forwarding and POP/IMAP → Enable IMAP.")
        elif "authentication failed" in error_msg.lower() or "invalid" in error_msg.lower():
            raise Exception("❌ Login Failed! Check that you entered the correct email and app password (not your regular Gmail password).")
        else:
            raise Exception(f"❌ Login failed: {error_msg}")

def fetch_emails_imap(mail, max_emails=50, offset=0):
    """Fetch emails using IMAP with pagination"""
    try:
        mail.select("inbox")
        
        # Search for all emails
        status, messages = mail.search(None, "ALL")
        email_ids = messages[0].split()
        
        # Reverse to get newest first
        email_ids = list(reversed(email_ids))
        
        # Calculate start and end indices for pagination
        start_idx = offset
        end_idx = offset + max_emails
        
        # Get the slice of emails for this batch
        batch_ids = email_ids[start_idx:end_idx]
        
        if not batch_ids:
            return []  # No more emails
        
        emails = []
        
        for email_id in batch_ids:
            try:
                status, msg_data = mail.fetch(email_id, "(RFC822)")
                
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        
                        # Get subject
                        subject = decode_header(msg["Subject"])[0][0]
                        if isinstance(subject, bytes):
                            subject = subject.decode()
                        
                        # Get sender
                        sender = msg.get("From")
                        
                        # Get body
                        body = ""
                        if msg.is_multipart():
                            for part in msg.walk():
                                if part.get_content_type() == "text/plain":
                                    body = part.get_payload(decode=True).decode(errors="ignore")
                                    break
                        else:
                            body = msg.get_payload(decode=True).decode(errors="ignore")
                        
                        emails.append({
                            "gmail_id": email_id.decode(),
                            "subject": subject or "No Subject",
                            "sender": sender or "Unknown",
                            "message": body
                        })
            except Exception as e:
                continue
        
        return emails
    except Exception as e:
        raise Exception(f"Failed to fetch emails: {str(e)}")

def delete_email_imap(mail, email_id):
    """Delete email using IMAP"""
    try:
        mail.select("inbox")
        mail.store(email_id, '+FLAGS', '\\Deleted')
        mail.expunge()
        return True
    except Exception as e:
        return False

def check_spam_keywords(message):
    """Check message against spam keyword dataset"""
    message_lower = message.lower()
    detected_keywords = []
    total_weight = 0
    
    for keyword, data in spam_keywords.items():
        if keyword in message_lower:
            detected_keywords.append({
                'keyword': keyword,
                'weight': float(data['weight']),  # Ensure Python float
                'category': str(data['category']),  # Ensure Python string
                'description': str(data['description'])  # Ensure Python string
            })
            total_weight += float(data['weight'])
    
    # Calculate keyword-based spam score (0-1)
    keyword_score = min(total_weight / 2, 1.0)  # Normalize to 0-1
    
    return keyword_score, detected_keywords

def check_spam(message):
    """Check if message is spam using ML model + keyword dataset"""
    # ML model prediction
    message_vector = vectorizer.transform([message])
    ml_prediction = model.predict(message_vector)[0]
    ml_probability = float(model.predict_proba(message_vector)[0][1])  # Convert to Python float
    
    # Keyword-based detection
    keyword_score, detected_keywords = check_spam_keywords(message)
    
    # Combined score (70% ML, 30% keywords)
    combined_score = (ml_probability * 0.7) + (keyword_score * 0.3)
    
    # Determine if spam (threshold: 0.5)
    is_spam = bool(combined_score >= 0.5)  # Convert to Python bool
    
    return is_spam, combined_score, detected_keywords

def authenticate_gmail():
    """Authenticate with Gmail API"""
    creds = None
    
    if os.path.exists("token.pkl"):
        with open("token.pkl", "rb") as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open("token.pkl", "wb") as token:
            pickle.dump(creds, token)
    
    service = build("gmail", "v1", credentials=creds)
    return service

def get_emails(service, max_results=50):
    """Fetch emails from Gmail"""
    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()
    
    messages = results.get("messages", [])
    emails = []
    
    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()
        
        payload = msg_data["payload"]
        headers = payload.get("headers", [])
        
        subject = ""
        sender = ""
        for header in headers:
            if header["name"] == "Subject":
                subject = header["value"]
            if header["name"] == "From":
                sender = header["value"]
        
        body = ""
        if "parts" in payload:
            for part in payload["parts"]:
                if part["mimeType"] == "text/plain":
                    if "data" in part["body"]:
                        body = base64.urlsafe_b64decode(
                            part["body"]["data"]
                        ).decode(errors="ignore")
        else:
            if "data" in payload["body"]:
                body = base64.urlsafe_b64decode(
                    payload["body"]["data"]
                ).decode(errors="ignore")
        
        emails.append({
            "gmail_id": msg["id"],
            "subject": subject,
            "sender": sender,
            "message": body
        })
    
    return emails

@app.route("/")
def index():
    """Home page"""
    if 'email' in session:
        return render_template("dashboard_enhanced.html", email=session['email'])
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    """Handle login"""
    try:
        email_address = request.form.get("email")
        password = request.form.get("password")
        
        # Test connection
        mail = get_imap_connection(email_address, password)
        mail.logout()
        
        # Store in session
        session['email'] = email_address
        session['password'] = password
        
        return jsonify({"success": True, "message": "Login successful"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 401

@app.route("/logout")
def logout():
    """Handle logout"""
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
def dashboard():
    """Dashboard page"""
    if 'email' not in session:
        return redirect(url_for("index"))
    return render_template("dashboard_enhanced.html", email=session['email'])

@app.route("/scan_stream")
def scan_stream():
    """Stream scanning progress to client"""
    # Capture session values before generator starts
    if 'email' not in session or 'password' not in session:
        return Response(
            f"data: {json.dumps({'status': 'error', 'message': 'Not logged in'})}\n\n",
            mimetype="text/event-stream"
        )
    
    user_email = session['email']
    user_password = session['password']
    
    # Get current offset from session, default to 0
    current_offset = session.get('email_offset', 0)
    
    def generate():
        try:
            yield f"data: {json.dumps({'status': 'connecting', 'message': 'Connecting to Gmail...'})}\n\n"
            time.sleep(0.5)
            
            mail = get_imap_connection(user_email, user_password)
            
            yield f"data: {json.dumps({'status': 'fetching', 'message': 'Fetching emails from inbox...'})}\n\n"
            time.sleep(0.5)
            
            emails = fetch_emails_imap(mail, max_emails=50, offset=current_offset)
            total = len(emails)
            
            if total == 0:
                yield f"data: {json.dumps({'status': 'complete', 'total': 0, 'spam_count': 0, 'clean_count': 0, 'message': 'No more emails to scan'})}\n\n"
                mail.logout()
                return
            
            yield f"data: {json.dumps({'status': 'scanning', 'message': f'Found {total} emails. Starting scan...', 'total': total})}\n\n"
            time.sleep(0.5)
            
            results = []
            spam_count = 0
            
            for idx, email in enumerate(emails):
                content = email["subject"] + " " + email["message"]
                is_spam, prob, keywords = check_spam(content)
                
                if is_spam:
                    spam_count += 1
                
                result = {
                    "gmail_id": email["gmail_id"],
                    "subject": email["subject"],
                    "sender": email["sender"],
                    "message": email["message"][:200],
                    "is_spam": bool(is_spam),  # Ensure it's a proper boolean
                    "prob": round(prob * 100, 2),
                    "keywords": [k['keyword'] for k in keywords[:5]],  # Top 5 keywords
                    "categories": list(set([k['category'] for k in keywords]))  # Unique categories
                }
                results.append(result)
                
                progress = {
                    "status": "progress",
                    "current": idx + 1,
                    "total": total,
                    "percent": round((idx + 1) / total * 100, 1),
                    "spam_count": spam_count,
                    "email": result
                }
                
                yield f"data: {json.dumps(progress)}\n\n"
                time.sleep(0.1)
            
            mail.logout()
            
            final = {
                "status": "complete",
                "total": total,
                "spam_count": spam_count,
                "clean_count": total - spam_count
            }
            
            yield f"data: {json.dumps(final)}\n\n"
            
        except Exception as e:
            error = {"status": "error", "message": str(e)}
            yield f"data: {json.dumps(error)}\n\n"
    
    return Response(generate(), mimetype="text/event-stream")

@app.route("/delete_email", methods=["POST"])
def delete_email():
    """Delete a specific email"""
    try:
        if 'email' not in session or 'password' not in session:
            return jsonify({"success": False, "message": "Not logged in"}), 401
        
        data = request.json
        email_id = data.get("email_id")
        
        mail = get_imap_connection(session['email'], session['password'])
        success = delete_email_imap(mail, email_id.encode())
        mail.logout()
        
        if success:
            return jsonify({"success": True, "message": "Email deleted"})
        else:
            return jsonify({"success": False, "message": "Failed to delete"}), 500
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route("/update_offset", methods=["POST"])
def update_offset():
    """Update the email offset for pagination"""
    try:
        if 'email' not in session:
            return jsonify({"success": False, "message": "Not logged in"}), 401
        
        data = request.json
        scanned_count = data.get("scanned_count", 0)
        
        # Update offset in session
        current_offset = session.get('email_offset', 0)
        session['email_offset'] = current_offset + scanned_count
        
        return jsonify({
            "success": True, 
            "new_offset": session['email_offset']
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route("/reset_offset", methods=["POST"])
def reset_offset():
    """Reset the email offset to start from beginning"""
    try:
        if 'email' not in session:
            return jsonify({"success": False, "message": "Not logged in"}), 401
        
        session['email_offset'] = 0
        
        return jsonify({"success": True, "offset": 0})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500
def delete_all_spam():
    """Delete all spam emails"""
    try:
        if 'email' not in session or 'password' not in session:
            return jsonify({"success": False, "message": "Not logged in"}), 401
        
        data = request.json
        spam_ids = data.get("spam_ids", [])
        
        if not spam_ids:
            return jsonify({"success": False, "message": "No spam emails to delete"}), 400
        
        mail = get_imap_connection(session['email'], session['password'])
        
        deleted_count = 0
        for email_id in spam_ids:
            if delete_email_imap(mail, email_id.encode()):
                deleted_count += 1
        
        mail.logout()
        
        return jsonify({
            "success": True, 
            "message": f"Deleted {deleted_count} spam emails",
            "deleted_count": deleted_count
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, threaded=True)
