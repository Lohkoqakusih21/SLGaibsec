import os
import re
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import uvicorn

app = FastAPI(title="GaibSec API", description="AI-powered invisible threat detection")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure upload directory exists
UPLOAD_DIR = "logs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class AnalysisResult(BaseModel):
    threat_level: str
    threat_type: str
    confidence: float
    detected_patterns: List[str]
    recommendation: str
    raw_log_preview: str

def analyze_log_content(content: str) -> AnalysisResult:
    """
    Hybrid detection:
    - Rule-based keyword & pattern matching
    - Simulated AI to generate recommendation
    """
    content_lower = content.lower()
    patterns_found = []
    threat_type = "Normal Activity"
    threat_level = "LOW"
    confidence = 0.1

    # Rule 1: Brute Force / Multiple Failed Logins
    failed_logins = re.findall(r"failed password|authentication failure|login failed", content_lower)
    if len(failed_logins) >= 3:
        patterns_found.append(f"Multiple failed login attempts ({len(failed_logins)} detected)")
        threat_type = "Brute Force Attempt"
        threat_level = "HIGH"
        confidence = 0.9

    # Rule 2: SQL Injection patterns
    sql_patterns = re.findall(r"(\bunion\b.*\bselect\b|\bselect\b.*\bfrom\b.*\bwhere\b.*=.*'|\b' or '1'='1|\b--\s*$)", content_lower)
    if sql_patterns:
        patterns_found.append("SQL Injection pattern detected")
        threat_type = "SQL Injection Attempt"
        threat_level = "CRITICAL"
        confidence = 0.95

    # Rule 3: Port Scanning
    port_scan = re.findall(r"scan from|port scan|nmap", content_lower)
    if port_scan:
        patterns_found.append("Port scanning activity")
        threat_type = "Reconnaissance Scan"
        threat_level = "MEDIUM"
        confidence = 0.7

    # Rule 4: Suspicious IPs (dummy private IP)
    suspicious_ips = re.findall(r"192\.168\.\d+\.\d+", content)
    if suspicious_ips and threat_level == "LOW":
        patterns_found.append(f"Suspicious internal IP(s): {', '.join(set(suspicious_ips))}")
        threat_type = "Unusual Internal Traffic"
        threat_level = "MEDIUM"
        confidence = 0.6

    # Generate AI-style recommendation based on threat type
    recommendations = {
        "Brute Force Attempt": "Block source IP temporarily, enable rate limiting, and enforce 2FA.",
        "SQL Injection Attempt": "Sanitize all user inputs, use parameterized queries, and deploy WAF rules.",
        "Reconnaissance Scan": "Review firewall rules, limit exposed ports, and monitor further activity.",
        "Unusual Internal Traffic": "Investigate internal host, check for lateral movement.",
        "Normal Activity": "Continue monitoring. No immediate action required."
    }
    recommendation = recommendations.get(threat_type, "Analyze further with deeper inspection.")

    # Confidence adjustment
    if not patterns_found:
        confidence = 0.2
        threat_level = "LOW"
        threat_type = "No Significant Threat"

    preview = "\n".join(content.splitlines()[:5])  # first 5 lines

    return AnalysisResult(
        threat_level=threat_level,
        threat_type=threat_type,
        confidence=round(confidence, 2),
        detected_patterns=patterns_found,
        recommendation=recommendation,
        raw_log_preview=preview
    )

@app.post("/upload", response_model=AnalysisResult)
async def upload_log(file: UploadFile = File(...)):
    content = await file.read()
    text_content = content.decode("utf-8", errors="ignore")
    
    # Save log file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(content)
    
    result = analyze_log_content(text_content)
    return result

@app.get("/health")
def health():
    return {"status": "GaibSec is watching the unseen."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)