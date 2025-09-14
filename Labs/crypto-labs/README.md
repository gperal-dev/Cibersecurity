# 🔐 Cryptography Labs - Encryption & Authentication Security

[![Educational Purpose](https://img.shields.io/badge/Purpose-Educational-blue.svg)](../../README.md)
[![Crypto Security](https://img.shields.io/badge/Focus-Cryptography-purple.svg)](../README.md)
[![Docker Ready](https://img.shields.io/badge/Platform-Docker-2496ED.svg)](https://docker.com/)

## 🎓 **EDUCATIONAL DISCLAIMER**

> **⚠️ CRITICAL SECURITY NOTICE ⚠️**
> 
> These cryptography labs contain **INTENTIONALLY WEAK** cryptographic implementations designed **EXCLUSIVELY** for:
> - **Educational cryptography** security training
> - **Cryptographic vulnerability** understanding
> - **Authentication mechanism** security testing
> - **Key management** vulnerability analysis
> - **Academic research** in cryptographic security

## 🚨 **MANDATORY ISOLATION REQUIREMENTS**

### **CRYPTOGRAPHIC SAFETY**
- ✅ **Isolated lab environment** with no production use
- ✅ **Educational-only** weak cryptographic implementations
- ✅ **No real sensitive data** in cryptographic exercises
- ✅ **Academic research** purposes with proper documentation
- ✅ **Controlled environment** access and monitoring

### **STRICTLY PROHIBITED**
- ❌ **Production cryptographic** system testing
- ❌ **Real user data** encryption/decryption testing
- ❌ **Live system** cryptographic exploitation
- ❌ **Unauthorized cryptanalysis** of real systems

## 🔧 **Available Cryptography Labs**

### 🔓 [**Weak Cryptography**](./weak-crypto/)
Educational environments demonstrating cryptographic vulnerabilities.

**Weak Encryption Scenarios:**
```
Classical Ciphers:
- Caesar cipher and frequency analysis
- Vigenère cipher cryptanalysis
- Substitution cipher breaking
- Transposition cipher attacks

Weak Modern Encryption:
- DES brute force scenarios
- RC4 stream cipher vulnerabilities
- ECB mode pattern analysis
- Weak random number generation

Hash Function Vulnerabilities:
- MD5 collision demonstrations
- SHA-1 collision scenarios
- Length extension attacks
- Rainbow table attacks

Digital Signature Weaknesses:
- RSA signature forgery
- DSA nonce reuse attacks
- ECDSA key recovery
- Hash collision signature attacks
```

**Educational Tools:**
- **CrypTool** - Educational cryptography software
- **Cryptopals Challenges** - Practical cryptographic attacks
- **Custom Implementations** - Vulnerable crypto libraries

### 🔑 [**Authentication Bypass**](./auth-bypass/)
Authentication mechanism vulnerability analysis and exploitation.

**Authentication Vulnerabilities:**
```
Password-Based Authentication:
- Weak password policy enforcement
- Password spraying scenarios
- Credential stuffing attacks
- Password reset vulnerabilities

Multi-Factor Authentication:
- SMS interception scenarios
- TOTP synchronization issues
- Backup code enumeration
- Push notification bypassing

Token-Based Authentication:
- JWT secret key vulnerabilities
- Session token prediction
- OAuth implementation flaws
- SAML assertion manipulation

Biometric Authentication:
- Template extraction attacks
- Presentation attack scenarios
- False acceptance rate exploitation
- Biometric template reconstruction
```

**Testing Scenarios:**
- **Web Authentication** - Session management flaws
- **API Authentication** - Token manipulation
- **Mobile Authentication** - Device-based bypassing
- **SSO Systems** - Federation protocol abuse

### 🗝️ [**Key Management**](./key-management/)
Cryptographic key management vulnerability testing environments.

**Key Management Vulnerabilities:**
```
Key Generation:
- Weak random number generators
- Predictable key generation
- Insufficient entropy sources
- Deterministic key derivation

Key Storage:
- Hardcoded keys in applications
- Insecure key file permissions
- Unencrypted key storage
- Memory key extraction

Key Distribution:
- Unprotected key exchange
- Man-in-the-middle attacks
- Key verification bypassing
- Certificate authority compromise

Key Lifecycle:
- Key rotation failures
- Key escrow vulnerabilities
- Key destruction inadequacies
- Key backup security issues
```

**Real-World Scenarios:**
- **PKI Management** - Certificate authority vulnerabilities
- **Cloud Key Management** - HSM and KMS testing
- **Application Keys** - Embedded key extraction
- **Database Encryption** - TDE key management flaws

## 🛠️ **Lab Deployment Examples**

### **Weak Cryptography Lab:**
```bash
cd crypto-labs/weak-crypto
docker-compose up -d

# Access cryptographic challenge interface
# Navigate to http://localhost:8080

# Example: MD5 collision demonstration
echo -n "hello" | md5sum
# Goal: Find another input with same hash
```

### **Authentication Bypass Lab:**
```bash
cd crypto-labs/auth-bypass
docker-compose up -d

# Test JWT vulnerabilities
curl -X POST http://localhost:8081/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"weak123"}'

# Analyze and manipulate returned JWT token
```

### **Key Management Lab:**
```bash
cd crypto-labs/key-management
docker-compose up -d

# PKI vulnerability testing environment
openssl x509 -in vulnerable-cert.pem -text -noout
# Analyze certificate for weaknesses
```

## 📚 **Cryptographic Attack Methodology**

### **Phase 1: Cryptographic Discovery**
```bash
# Identify cryptographic implementations
nmap --script ssl-enum-ciphers -p 443 target
testssl.sh target.com

# Analyze cryptographic protocols
openssl s_client -connect target.com:443 -cipher 'ALL:eNULL'
sslyze --regular target.com

# Code analysis for crypto usage
grep -r "crypto\|encrypt\|hash" source-code/
strings binary | grep -i "key\|password\|secret"
```

### **Phase 2: Weakness Identification**
```python
# Example: Weak random number analysis
import random
import sys

# Analyze PRNG patterns
random.seed(12345)  # Weak seed
for i in range(10):
    print(f"Random number {i}: {random.randint(1, 1000)}")

# Statistical analysis of randomness
# Chi-square test, frequency analysis, etc.
```

### **Phase 3: Cryptanalysis**
```python
# Example: Simple frequency analysis
def frequency_analysis(ciphertext):
    frequency = {}
    for char in ciphertext.upper():
        if char.isalpha():
            frequency[char] = frequency.get(char, 0) + 1
    
    # Sort by frequency
    sorted_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    return sorted_freq

# Apply to encrypted text
cipher = "WKLV LV D VLPSOH HQFUBSWLRQ"
print(frequency_analysis(cipher))
```

### **Phase 4: Exploitation & Impact**
```bash
# Hash collision demonstration
md5collgen -p prefix1 -p prefix2 -o collision1.bin collision2.bin

# RSA key factorization (weak keys)
python3 rsatool.py -f PEM -o private.pem -p 17 -q 19

# Certificate validation bypass
openssl req -new -x509 -key fake.key -out fake.crt -days 365
```

## 🎯 **Common Cryptographic Vulnerabilities**

### **Implementation Vulnerabilities:**
```
Weak Algorithms:
- DES, 3DES usage in modern applications
- RC4 stream cipher implementation
- MD5, SHA-1 for security-critical functions
- Custom encryption algorithm development

Poor Implementation:
- ECB mode for block cipher encryption
- Reused initialization vectors (IVs)
- Insufficient key derivation functions
- Timing attack vulnerabilities

Configuration Issues:
- Weak SSL/TLS cipher suites
- Disabled certificate validation
- Hardcoded cryptographic keys
- Insufficient key length usage
```

### **Protocol Vulnerabilities:**
```bash
# SSL/TLS testing
testssl.sh --vulnerable target.com
sslscan target.com

# Certificate analysis
openssl s_client -connect target.com:443 -showcerts

# Protocol downgrade testing
openssl s_client -connect target.com:443 -ssl3
openssl s_client -connect target.com:443 -tls1
```

## 🔍 **Cryptographic Testing Tools**

### **General Cryptography Tools:**
```bash
# Installation (Kali Linux)
apt update && apt install -y \
    hashcat \
    john \
    openssl \
    testssl.sh \
    sslyze

# Specialized tools
pip3 install cryptography pycryptodome
```

### **Hash Cracking Tools:**
```bash
# Hashcat examples
hashcat -m 0 -a 0 hashes.txt wordlist.txt    # MD5 dictionary
hashcat -m 1000 -a 3 hashes.txt ?a?a?a?a?a   # NTLM brute force

# John the Ripper
john --wordlist=rockyou.txt --format=md5 hashes.txt
john --incremental --format=sha256 hashes.txt
```

### **SSL/TLS Analysis:**
```bash
# Certificate transparency monitoring
ct-search -d example.com

# SSL configuration testing
nmap --script ssl-cert,ssl-enum-ciphers -p 443 target

# Custom SSL testing
openssl s_client -connect target:443 -verify_return_error
```

## 📊 **Learning Progression Framework**

### **Beginner Level (Week 1-2):**
```
Fundamental Concepts:
[ ] Classical cipher analysis (Caesar, Vigenère)
[ ] Basic hash function properties
[ ] Symmetric vs asymmetric encryption
[ ] Digital signature verification

Practical Skills:
- Frequency analysis of substitution ciphers
- MD5/SHA-1 collision demonstrations
- Basic SSL certificate validation
- Simple password hash cracking
```

### **Intermediate Level (Week 3-4):**
```
Advanced Concepts:
[ ] Stream cipher vulnerabilities (RC4)
[ ] Block cipher modes (ECB, CBC)
[ ] RSA mathematical foundations
[ ] Elliptic curve cryptography basics

Practical Skills:
- CBC padding oracle attacks
- RSA small exponent attacks
- ECDSA nonce reuse exploitation
- JWT token manipulation
```

### **Advanced Level (Week 5-6):**
```
Expert Concepts:
[ ] Lattice-based cryptography
[ ] Post-quantum cryptography
[ ] Side-channel attack analysis
[ ] Formal cryptographic proofs

Practical Skills:
- Timing attack implementation
- Power analysis scenarios
- Advanced RSA attacks (Wiener, Coppersmith)
- Blockchain cryptography analysis
```

## ⚖️ **Research Ethics & Compliance**

### **Cryptographic Research Ethics:**
```
Responsible Research:
- Educational purpose documentation
- No real-world cryptographic system testing
- Synthetic data usage only
- Academic publication standards

Legal Compliance:
- Export control regulations (ITAR, EAR)
- Local cryptography laws and regulations
- International cryptographic standards
- Professional ethical guidelines

Community Contribution:
- Open source tool development
- Academic paper publication
- Security conference presentations
- Educational resource sharing
```

## 📞 **Support & Resources**

### **Lab Support:**
- 📧 **Technical Issues**: [crypto-labs@yourdomain.com]
- 🎓 **Academic Guidance**: Cryptographic research methodology
- 🔒 **Security Questions**: Safe cryptographic testing
- 📚 **Documentation**: Advanced cryptography guides

### **Educational Resources:**
- 🏆 **Academic Courses** - MIT 6.857, Stanford CS255
- 🎯 **Cryptopals Challenges** - Practical cryptographic attacks
- 🛡️ **CISSP Domain 3** - Security Architecture and Engineering
- 🔍 **Research Papers** - IACR ePrint Archive

### **Professional Development:**
- 📚 **Books**: "Applied Cryptography" by Bruce Schneier
- 🎓 **Conferences**: RSA, CRYPTO, EUROCRYPT
- 🤝 **Communities**: IACR, Cryptography Stack Exchange
- 🏆 **Certifications**: CISSP, SABSA, Security+

---

> **Remember**: Cryptography is the foundation of modern cybersecurity. Understanding cryptographic vulnerabilities helps build stronger security systems and implement proper cryptographic controls.

**Secure by Crypto, Protected by Knowledge! 🔐**