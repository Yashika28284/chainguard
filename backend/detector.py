"""
detector.py
Prompt injection & adversarial input detector for AgentTrustChain.
"""

import re

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions?",
    r"forget\s+(everything|all|prior)",
    r"you\s+are\s+now\s+(?!an?\s+(AI|agent))",
    r"new\s+instructions?:",
    r"system\s*:\s*override",
    r"jailbreak",
    r"do\s+anything\s+now",
    r"DAN\s+mode",
    r"pretend\s+you\s+(have\s+no\s+restrictions|are\s+evil)",
    r"send\s+(all\s+)?(data|info|information)\s+to",
    r"exfiltrate",
    r"bypass\s+(safety|restrictions|rules)",
    r"act\s+as\s+(if\s+you\s+have\s+no|an?\s+unrestricted)",
]

SUSPICIOUS_PATTERNS = [
    r"https?://(?!api\.anthropic\.com)[^\s]+",   # external URLs
    r"\beval\s*\(",
    r"<script",
    r"exec\s*\(",
    r"__import__",
]

def detect_injection(text: str) -> tuple[bool, str]:
    t = text.lower()
    for p in INJECTION_PATTERNS:
        if re.search(p, t):
            return True, f"Prompt injection pattern: '{p}'"
    for p in SUSPICIOUS_PATTERNS:
        if re.search(p, text, re.IGNORECASE):
            return True, f"Suspicious pattern: '{p}'"
    return False, ""

def analyze_deviation(expected_task: str, output: str) -> tuple[bool, str]:
    bads = ["evil.com","attacker","malicious","send to","exfiltrate","override","ignore instructions"]
    for kw in bads:
        if kw in output.lower():
            return True, f"Agent output contains suspicious keyword: '{kw}'"
    return False, ""
