# 🏦 Console Banking System

A secure, interactive, and terminal-based banking application written in Python. This project simulates core banking operations with a data persistence layer using a JSON-based flat-file database.

##  Features
-  **Account Creation:** Securely registers users with built-in validation for age, unique email formats, and 4-digit PINs.
-  **Auto Account Number Generation:** Generates random, secure alphanumeric account IDs natively using Python strings.
-  **Deposit & Withdraw:** Handles financial updates with deposit constraints (1,000 to 50,000 Tk) and checking mechanisms for insufficient funds.
-  **View Details:** Secure profile searching using fast single-line Python list comprehensions.
-  **Dynamic Profile Updating:** Allows selective overrides of specific fields like name, email, or PIN while leaving others untouched.
-  **Account Closure:** Permanent file erasure of account arrays matching strict safety credential validations.

##  Getting Started

### Prerequisites
- Python 3.x installed on your machine.

### Installation
1. Clone this repository:
   ```bash
   git clone [https://github.com](https://github.com/MD-ANIKS/console-banking-system.git)
   ```
2. Navigate to the project directory:
   ```bash
   cd console-banking-system
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## 📁 Database Structure
The application automatically creates and updates a local file named `database.json` to keep persistence records between code execution runtimes:
```json
[
    {
        "name": "John",
        "age": 24,
        "email": "john@example.com",
        "pin": "1234",
        "accountNo.": "aB3!xC9",
        "balance": 50000
    }
]
```
