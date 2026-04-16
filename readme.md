# 🔐 Fahril Security Tools

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-Educational-green)](LICENSE)
[![Termux](https://img.shields.io/badge/Termux-Compatible-red)](https://termux.com)

**Security Detection Tools** untuk mendeteksi kerentanan web (SQLi, XSS, IDOR). Dibuat untuk pembelajaran etical hacking.

## 🚀 Fitur

- ✅ SQL Injection Detection (Error-based & Time-based)
- ✅ XSS Scanner (Reflected & Stored)
- ✅ IDOR Testing
- ✅ Support HTTP/HTTPS
- ✅ Multi-threading
- ✅ JSON Report

## 📱 Install di Termux (Android)

```bash
pkg update && pkg upgrade
pkg install python git
pip install requests
git clone https://github.com/fahril/security-tools
cd security-tools
python sqli_detector.py --help