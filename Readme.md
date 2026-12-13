# OpenSSL Key and Sign Utility

A modern, clean graphical utility built with **Python** and **CustomTkinter** that provides a sleek user interface for generating RSA key pairs, digitally signing files, and verifying cryptographic signatures using the OpenSSL command-line tool.

---

## What This App Does

1. **RSA Key Generation**: Generates a secure public and private RSA key pair (`private_key.pem` and `public_key.pem`) and saves them to user-selected directories.
2. **File Signing**: Generates a cryptographically secure SHA-256 digital signature (`.sig`) for any asset or file using an RSA private key.
3. **Signature Verification**: Verifies the authenticity and integrity of a signed file using its public key and corresponding signature file.

---

## Prerequisites

- **Python 3.8+**: Ensure Python is installed on your system.
- **OpenSSL**: Ensure OpenSSL is installed and accessible from your system PATH (built-in on most Linux/macOS systems; available via Git Bash / OpenSSL binaries on Windows).

---

## Installation

1. Clone or download the repository.
2. Install the required modern UI dependency:
   ```shell
   pip install customtkinter
   ```

---

## Usage

Run the utility script from your terminal:

```shell
python openssl_key_and_sign_utility.py
```

### Interface Tabs

- **1. Key Generation**: Select destination directories for your private and public key files, then click **Generate RSA Keys**.
- **2. File Signing**: Choose the target file you want to sign, select your private key file (`private_key.pem`), specify the output location for your signature file, and click **Sign File**.
- **3. Verification**: Select the target file, its signature file (`.sig`), and the matching public key file (`public_key.pem`), then click **Verify Signature** to confirm file integrity.
