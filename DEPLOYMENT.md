# SecurePass Password Manager - Deployment Guide

## Project Structure

```
securepass/
├── app/                 # Main application package
│   ├── __init__.py      # Package initializer
│   ├── app.py           # Main Flask application
│   ├── database.py      # Database operations
│   └── encryption_helper.py  # Password encryption utilities
├── config/              # Configuration files
│   ├── .env             # Environment variables (not in version control)
│   └── .env.example     # Example environment variables
├── data/                # Application data
│   └── password_manager.db  # SQLite database
├── static/              # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── templates/           # HTML templates
├── tests/               # Test files
├── requirements.txt     # Python dependencies
├── run.py              # Application entry point
├── wsgi.py             # WSGI entry point for production
├── Dockerfile          # Docker configuration
├── docker-compose.yml  # Docker Compose configuration
├── Procfile            # Heroku deployment configuration
├── setup.py            # Python package setup
├── .gitignore          # Git ignore file
└── README.md           # Project documentation
```

## Deployment Options

### 1. Local Development Deployment

1. Clone or copy the project files
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   - Copy `config/.env.example` to `config/.env`
   - Update the values in `.env` with your configuration

5. Run the application:
   ```bash
   python run.py
   ```

   The application will be available at `http://localhost:5000`

### 2. Production Deployment with Gunicorn

1. Follow steps 1-4 from Local Development Deployment

2. Install Gunicorn:
   ```bash
   pip install gunicorn
   ```

3. Run with Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:8000 wsgi:app
   ```

### 3. Docker Deployment

1. Build the Docker image:
   ```bash
   docker build -t securepass .
   ```

2. Run the container:
   ```bash
   docker run -p 8000:8000 -v $(pwd)/data:/app/data -v $(pwd)/config:/app/config securepass
   ```

### 4. Docker Compose Deployment

1. Run with Docker Compose:
   ```bash
   docker-compose up -d
   ```

### 5. Heroku Deployment

1. Create a new Heroku app:
   ```bash
   heroku create your-app-name
   ```

2. Set environment variables:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set SENDER_EMAIL=your-email@example.com
   heroku config:set SENDER_PASSWORD=your-email-password
   ```

3. Deploy:
   ```bash
   git push heroku main
   ```

## Environment Variables

The following environment variables can be configured in `config/.env`:

- `SECRET_KEY`: Flask secret key for sessions
- `SMTP_SERVER`: Email SMTP server (default: smtp.gmail.com)
- `SMTP_PORT`: Email SMTP port (default: 587)
- `SENDER_EMAIL`: Email address for sending password reset emails
- `SENDER_PASSWORD`: Password for the sender email account
- `EMAIL_USE_TLS`: Whether to use TLS for email (default: True)
- `HOST`: Host to bind the application to (default: 127.0.0.1)
- `PORT`: Port to bind the application to (default: 5000)
- `DEBUG`: Enable debug mode (default: False)

## Database

The application uses SQLite for data storage. The database file is located at `data/password_manager.db`.

For production deployments, consider migrating to PostgreSQL or MySQL for better performance and reliability.

## Security Considerations

1. Always use strong passwords for admin accounts
2. Keep the `.env` file secure and never commit it to version control
3. Use HTTPS in production
4. Regularly backup the database file
5. Consider using environment variables for sensitive configuration instead of `.env` files in production
6. Keep dependencies updated
7. Use a reverse proxy like Nginx in production

## Backup and Recovery

Regularly backup the `data/password_manager.db` file. This file contains all user accounts and encrypted passwords.

## Scaling

For high-traffic applications, consider:

1. Using a production-grade database like PostgreSQL
2. Implementing a caching layer with Redis
3. Using a CDN for static assets
4. Deploying multiple instances behind a load balancer