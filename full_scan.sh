#!/bin/bash
# Full Scan - Fahril Security Tools

echo "🚀 Starting SQL Injection Scan..."
python sqli_detector.py "http://testphp.vulnweb.com/artists.php?artist=1"

echo ""
echo "🎯 Starting XSS Scan..."
python xss_detector.py "http://testhtml5.vulnweb.com" --parameter search

echo ""
echo "✅ Scan completed!"