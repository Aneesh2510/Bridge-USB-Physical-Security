# Bridge – USB Endpoint Security & Access Control System

A Windows-based endpoint security application designed to protect systems against unauthorized USB access, malware introduction, and internal security threats through real-time USB monitoring, multi-layer authentication, and intelligent access control.

## Overview

USB storage devices are one of the most common vectors for malware injection, data exfiltration, and unauthorized system access. Traditional USB blocking solutions either completely disable USB ports or provide limited control over connected devices.

Bridge addresses this problem by providing a secure, administrator-controlled USB access management system that combines device whitelisting, two-factor authentication, real-time monitoring, and automated security checks to ensure only authorized users can access approved USB devices.

---

## Key Features

- Real-time USB device detection and monitoring
- USB device whitelisting using unique device identifiers
- Administrator authentication for sensitive operations
- Email-based Two-Factor Authentication (2FA) using OTP
- Automatic USB authorization workflow
- Activity logging and audit trail
- User registration and USB registration management
- Secure administrative dashboard
- Background monitoring service
- Windows startup integration
- Standalone Windows executable (.exe)

---

## Security Workflow

```text
USB Connected
        │
        ▼
Detect USB Device
        │
        ▼
Check Device Whitelist
        │
        ▼
Registered User Verification
        │
        ▼
Generate Email OTP
        │
        ▼
OTP Verification
        │
        ▼
Grant USB Access
```

This layered authentication process ensures that both the USB device and the user are verified before access is granted.

---

## System Architecture

The application follows a modular architecture consisting of:

- Authentication Module
- USB Monitoring Module
- Device Whitelisting Module
- OTP Verification Module
- Administrative Dashboard
- Activity Logging Module
- SQLite Database Layer

---

## Technologies Used

### Programming Language

- Python

### GUI Framework

- Tkinter

### Database

- SQLite

### Authentication

- Email OTP (SMTP)

### Windows Services

- WMI
- Windows Task Scheduler
- Windows Registry

### Packaging

- PyInstaller

### Security Concepts

- Endpoint Security
- USB Access Control
- Device Whitelisting
- Two-Factor Authentication (2FA)
- Activity Logging
- Secure Authentication
- Principle of Least Privilege

---

## Project Objectives

- Prevent unauthorized USB device access
- Reduce the risk of malware injection
- Protect sensitive organizational data
- Strengthen endpoint security
- Provide secure administrative control over USB devices
- Improve security through layered authentication

---

## Challenges

- Designing a secure authentication workflow
- Implementing reliable real-time USB detection
- Managing Windows system-level permissions
- Integrating email-based OTP verification
- Ensuring seamless background monitoring
- Maintaining system performance while continuously monitoring USB events

---

## Future Enhancements

- Fingerprint authentication
- Face recognition login
- Device behavior analytics
- Enterprise policy management
- Active Directory integration
- Cloud-based centralized monitoring
- Remote administration dashboard
- USB malware sandboxing
- Cross-platform support (Linux/macOS)

---

## Screenshots

> Add screenshots of:

- Login Screen
- Dashboard
- USB Detection
- OTP Verification
- Admin Panel
- Activity Logs

---

## Learning Outcomes

This project strengthened my understanding of:

- Python Application Development
- Windows Endpoint Security
- Authentication & Authorization
- USB Device Management
- Desktop Application Development
- SQLite Database Management
- Secure Software Design
- Cybersecurity Best Practices
- Problem Solving
- Software Architecture

---

## Author

**Aneesh Prabu**

Computer Science Undergraduate (Cyber Security)

GitHub: https://github.com/Aneesh2510

LinkedIn: https://linkedin.com/in/aneeshprabu2510
