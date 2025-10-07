# SecurePass Password Manager

A secure, encrypted password manager with advanced security features and multiple recovery options.

## Features

- **AES-128 Encryption**: All passwords are encrypted using industry-standard AES-128 encryption
- **PBKDF2 Key Derivation**: Master passwords are securely hashed with PBKDF2 using 100,000 iterations
- **Zero-Knowledge Architecture**: The system never stores or can access your plain text passwords
- **Secure Password Recovery**: Multiple recovery options including email-based reset and recovery keys
- **Email Collection**: Email addresses collected during registration for password recovery
- **Password Generator**: Built-in secure password generator for creating strong passwords
- **Dark Theme UI**: Modern, attractive dark-themed user interface
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Database Integration**: SQLite database for improved data consistency, concurrency handling, and performance

## Security Features

### Encryption
- AES-128 encryption for all stored passwords
- PBKDF2 key derivation with 100,000 iterations for master password hashing
- Unique salt for each password entry
- Initialization vectors (IV) for encryption

### Password Recovery
- **Email-Based Reset**: Secure time-limited tokens sent via email to registered address
- **Recovery Keys**: Cryptographically secure recovery keys for account access
- **Zero-Knowledge**: System cannot recover original master passwords
- **Email Collection**: Email addresses collected during registration for recovery

### Additional Security
- Password visibility toggle for secure viewing
- Automatic session management
- Secure token generation using cryptographically secure random number generator

## Installation

### Prerequisites
- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. Clone or download the repository
2. Navigate to the project directory:
   ```bash
   cd "Password Manager"
   ```
3. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```
4. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```
5. Install required packages:
   ```bash
   pip install -r webapp/requirements.txt
   ```
6. Configure email settings (see [EMAIL_CONFIGURATION.md](EMAIL_CONFIGURATION.md))
7. Run the application:
   ```bash
   python webapp/app.py
   ```
8. Open your browser and navigate to `http://127.0.0.1:5002`

### Cross-Platform Scripts

The project includes startup scripts for different operating systems:
- **Windows**: `start_server.bat`
- **macOS/Linux**: `start_server.sh`

## Email Configuration

For production use, you need to configure email settings. See [EMAIL_CONFIGURATION.md](EMAIL_CONFIGURATION.md) for detailed instructions.

## Database Integration

The application now uses SQLite for data storage instead of file-based JSON storage. This provides:
- Better data consistency
- Improved concurrency handling
- Enhanced performance for large datasets
- Better data integrity

See [DATABASE.md](DATABASE.md) for detailed information about the database schema and implementation.

## Usage

### Creating an Account
1. Navigate to the Register page
2. Enter a username, email address, and strong master password
3. Confirm your master password
4. Click Register

### Generating a Recovery Key
1. After logging in, go to your Dashboard
2. Click "Generate Recovery Key"
3. Save the recovery key in a secure location
4. Click "Copy" to copy the key to your clipboard

### Adding Passwords
1. Click "Add Password" on your Dashboard
2. Enter the site name, URL, username, and password
3. Enter your master password to encrypt the entry
4. Click "Add Password"

### Retrieving Passwords
1. Click on any password entry in your list
2. Enter your master password in the decryption field
3. Click "Show" to reveal the password
4. Use "Copy" to copy the password to your clipboard

### Password Recovery

#### Email-Based Reset
1. Click "Forgot Password" on the login page
2. Enter your username
3. Check your email for the reset link (sent to your registered email address)
4. Click the reset link
5. Enter and confirm a new master password

#### Recovery Key Method
1. Click "Use Recovery Key" on the login page
2. Enter your username and recovery key
3. Set a new master password
4. Re-add your passwords (previous encrypted passwords are cleared)

## Project Structure

```
Password Manager/
├── webapp/
│   ├── app.py              # Main Flask application
│   ├── database.py         # Database integration
│   ├── encryption_helper.py # Encryption utilities
│   ├── requirements.txt    # Python dependencies
│   ├── templates/          # HTML templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── forgot_password.html
│   │   ├── reset_password.html
│   │   ├── use_recovery_key.html
│   │   └── recovery_reset_password.html
│   └── static/
│       ├── css/
│       │   └── style.css   # Styling
│       └── js/
│           └── main.js     # Client-side JavaScript
├── start_server.bat        # Windows startup script
├── start_server.sh         # macOS/Linux startup script
├── EMAIL_CONFIGURATION.md  # Email configuration documentation
├── RECOVERY.md             # Password recovery documentation
├── SECURITY.md             # Security implementation documentation
├── DATABASE.md             # Database integration documentation
├── README.md               # This file
└── test_email.py           # Email functionality demonstration
```

## Security Documentation

For detailed information about the security implementation and password recovery mechanisms, see:
- [RECOVERY.md](RECOVERY.md) - Comprehensive password recovery system documentation
- [SECURITY.md](SECURITY.md) - Detailed security implementation information
- [EMAIL_CONFIGURATION.md](EMAIL_CONFIGURATION.md) - Email configuration instructions
- [DATABASE.md](DATABASE.md) - Database integration documentation

## API Endpoints

### Authentication
- `GET /` - Home page
- `GET /register` - Registration page
- `POST /register` - Create new account
- `GET /login` - Login page
- `POST /login` - Authenticate user
- `GET /logout` - Log out user

### Password Recovery
- `GET /forgot_password` - Forgot password page
- `POST /forgot_password` - Request password reset
- `GET /reset_password/<token>` - Password reset page
- `POST /reset_password/<token>` - Process password reset
- `GET /use_recovery_key` - Use recovery key page
- `POST /use_recovery_key` - Authenticate with recovery key
- `GET /recovery_reset_password` - Recovery password reset page
- `POST /recovery_reset_password` - Process recovery password reset
- `POST /generate_recovery_key` - Generate new recovery key

### Dashboard
- `GET /dashboard` - User dashboard
- `GET /api/passwords` - Get all passwords for user
- `POST /api/passwords` - Add new password
- `POST /api/passwords/<id>/decrypt` - Decrypt specific password
- `POST /api/generate-password` - Generate secure password

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is for educational purposes. All rights reserved.

## Support

For support, please open an issue on the repository or contact the development team.