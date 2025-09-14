# 🌐 Web Security Labs - Application Vulnerability Testing

[![Educational Purpose](https://img.shields.io/badge/Purpose-Educational-blue.svg)](../../README.md)
[![Web Security](https://img.shields.io/badge/Focus-Web%20Applications-orange.svg)](../README.md)
[![Docker Ready](https://img.shields.io/badge/Platform-Docker-2496ED.svg)](https://docker.com/)

## 🎓 **EDUCATIONAL DISCLAIMER**

> **⚠️ CRITICAL SECURITY NOTICE ⚠️**
> 
> These web application security labs contain **INTENTIONALLY VULNERABLE** applications designed **EXCLUSIVELY** for:
> - **Educational web security** training and research
> - **OWASP Top 10** vulnerability practice
> - **Penetration testing** skill development
> - **Security assessment** methodology learning
> - **Academic coursework** and certification preparation

## 🚨 **MANDATORY ISOLATION REQUIREMENTS**

### **NETWORK ISOLATION**
- ✅ **Localhost binding only** (127.0.0.1)
- ✅ **No internet connectivity** for containers
- ✅ **Isolated Docker networks** 
- ✅ **Firewall protection** on host system
- ✅ **VPN-only access** if remote deployment needed

### **STRICTLY PROHIBITED**
- ❌ **Public internet** exposure
- ❌ **Production network** deployment
- ❌ **Shared hosting** environments
- ❌ **Corporate infrastructure** integration

## 🔧 **Available Web Security Labs**

### 🎯 [**DVWA (Damn Vulnerable Web Application)**](./dvwa/)
Classic vulnerable web application covering fundamental security flaws.

**Vulnerabilities Covered:**
- SQL Injection (GET/POST/Blind)
- Cross-Site Scripting (Reflected/Stored/DOM)
- Cross-Site Request Forgery (CSRF)
- File Upload vulnerabilities
- Command Injection
- Insecure File Inclusion

**Difficulty Levels:**
- **Low**: Basic vulnerabilities with minimal protection
- **Medium**: Some input validation and basic filtering
- **High**: Advanced protection mechanisms
- **Impossible**: Secure implementation examples

### 🐐 [**WebGoat (OWASP Training Application)**](./webgoat/)
Comprehensive OWASP Top 10 training platform with guided lessons.

**Learning Modules:**
- **A1: Injection** - SQL, NoSQL, LDAP, OS Command
- **A2: Broken Authentication** - Session management flaws
- **A3: Sensitive Data Exposure** - Cryptographic failures
- **A4: XML External Entities (XXE)** - XML processing vulnerabilities
- **A5: Broken Access Control** - Authorization bypasses
- **A6: Security Misconfiguration** - Default and weak configs
- **A7: Cross-Site Scripting (XSS)** - Comprehensive XSS training
- **A8: Insecure Deserialization** - Object injection attacks
- **A9: Using Components with Known Vulnerabilities**
- **A10: Insufficient Logging & Monitoring**

### 🔬 [**Mutillidae II**](./mutillidae/)
Feature-rich vulnerable web application with extensive vulnerability coverage.

**Advanced Features:**
- **OWASP Top 10** comprehensive coverage
- **Hint system** for guided learning
- **Tutorials and videos** integration
- **Capture-the-flag** style challenges
- **Web service** vulnerabilities (SOAP/REST)
- **AJAX security** testing scenarios

**Unique Vulnerabilities:**
- HTML5 security issues
- HTTP Response Splitting
- LDAP injection
- XPath injection
- Buffer overflow (client-side)

### 🏗️ [**Custom Vulnerable Applications**](./custom-apps/)
Specialized and modern web application security scenarios.

**Modern Web Technologies:**
- **React/Angular** SPA vulnerabilities
- **Node.js** security flaws
- **Python Flask/Django** vulnerable apps
- **PHP** security misconfigurations
- **API security** testing platforms

## 🛠️ **Quick Start Guide**

### **Prerequisites:**
```bash
# Ensure Docker and Docker Compose are installed
docker --version
docker-compose --version

# Create isolated lab network
docker network create --internal lab-network
```

### **Deploy DVWA Lab:**
```bash
cd web-security/dvwa
docker-compose up -d

# Access at http://localhost:8080
# Default credentials: admin/password
```

### **Deploy WebGoat Lab:**
```bash
cd web-security/webgoat
docker-compose up -d

# Access at http://localhost:8081
# Create your own user account
```

### **Deploy Mutillidae Lab:**
```bash
cd web-security/mutillidae
docker-compose up -d

# Access at http://localhost:8082
# No credentials needed for basic access
```

## 📚 **Learning Methodology**

### **Beginner Path (2-4 weeks):**
1. **DVWA - Low Level** - Basic vulnerability identification
2. **WebGoat - General** - OWASP Top 10 fundamentals
3. **Documentation** - Write up findings and methods

### **Intermediate Path (4-6 weeks):**
1. **DVWA - Medium Level** - Bypass basic protections
2. **WebGoat - Advanced** - Complex attack chains
3. **Mutillidae - Guided** - Use hints for complex scenarios

### **Advanced Path (6-8 weeks):**
1. **DVWA - High Level** - Advanced bypass techniques
2. **Custom Applications** - Real-world scenario practice
3. **CTF Challenges** - Competitive skill assessment

## 🎯 **Vulnerability Testing Methodology**

### **Phase 1: Reconnaissance**
```bash
# Application fingerprinting
whatweb http://localhost:8080
nikto -h http://localhost:8080

# Directory and file discovery
gobuster dir -u http://localhost:8080 -w /usr/share/wordlists/dirb/common.txt
```

### **Phase 2: Vulnerability Assessment**
```bash
# Automated vulnerability scanning
nuclei -u http://localhost:8080 -t /path/to/templates/

# Manual testing with Burp Suite or OWASP ZAP
# Configure proxy and intercept traffic
```

### **Phase 3: Exploitation**
```sql
-- SQL Injection example (Educational)
' UNION SELECT user, password FROM users-- 

-- XSS payload example
<script>alert('XSS Vulnerability Found')</script>
```

### **Phase 4: Documentation**
```markdown
# Vulnerability Report Template
## Vulnerability: SQL Injection
**Severity**: High
**Location**: /login.php - username parameter
**Impact**: Database access, data extraction
**Remediation**: Use parameterized queries
```

## 🔍 **Security Testing Tools**

### **Browser-Based Tools:**
- 🔧 **Burp Suite Community** - Web application testing
- 💻 **OWASP ZAP** - Automated security testing
- 📖 **Browser Developer Tools** - DOM analysis
- 🎯 **Web Developer Extensions** - Security analysis

### **Command-Line Tools:**
```bash
# Installation examples (Ubuntu/Debian)
sudo apt update
sudo apt install nikto dirb gobuster whatweb

# SQLMap for SQL injection testing
pip3 install sqlmap

# Nuclei for vulnerability scanning
go install -v github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest
```

### **Programming Tools:**
- 🌐 **Python Requests** - Custom HTTP testing
- 🔍 **Burp Extensions** - Custom vulnerability checks
- 📊 **Custom Scripts** - Automated testing frameworks

## 📊 **Progress Tracking**

### **Skill Assessment Checklist:**
```
SQL Injection:
[ ] Basic UNION-based injection
[ ] Blind SQL injection techniques
[ ] Time-based blind injection
[ ] Second-order SQL injection

Cross-Site Scripting:
[ ] Reflected XSS identification
[ ] Stored XSS exploitation
[ ] DOM-based XSS analysis
[ ] XSS filter bypass techniques

Access Control:
[ ] Horizontal privilege escalation
[ ] Vertical privilege escalation
[ ] Insecure direct object references
[ ] Missing function-level access control
```

### **Certification Preparation:**
- 🏆 **CEH Module 14** - Web Application Hacking
- 🎯 **OSWE** - Advanced Web Application Penetration Testing
- 🛡️ **GWEB** - GIAC Web Application Penetration Tester
- 🔍 **eWPT** - eLearnSecurity Web Application Penetration Tester

## ⚖️ **Legal & Ethical Guidelines**

### **Responsible Testing:**
```
Testing Ethics:
- Only test applications you own or have permission
- Document vulnerabilities for educational purposes
- Share knowledge responsibly with security community
- Follow responsible disclosure for real applications

Lab Environment Safety:
- Maintain network isolation at all times
- Regular security updates for host systems
- Proper credential management for lab access
- Environmental cleanup after testing sessions
```

## 📞 **Support & Resources**

### **Lab Support:**
- 📧 **Technical Issues**: [web-labs@yourdomain.com]
- 🎓 **Learning Guidance**: Web application security methodology
- 🔒 **Security Questions**: Safe lab deployment and isolation
- 📚 **Documentation**: Detailed vulnerability guides

### **Additional Resources:**
- 🤝 **OWASP Community** - Web application security resources
- 📋 **PortSwigger Academy** - Free web security training
- 🎯 **Web Security Academy** - Interactive learning platform
- 🏆 **Bug Bounty Platforms** - Real-world practice (HackerOne, Bugcrowd)

---

> **Remember**: Web applications are the most common attack vector in modern cybersecurity. Use these labs to develop strong defensive skills and understand how to build secure applications from the ground up.

**Secure Code, Secure Future! 🌐**