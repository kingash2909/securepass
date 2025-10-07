# Dockerfile for SecurePass Password Manager

# Use Python 3.9 slim image as base
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install additional dependencies for production
RUN pip install gunicorn

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash securepass
USER securepass

# Set environment variables
ENV HOST=0.0.0.0
ENV PORT=8000
ENV DEBUG=False

# Run the application with Gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "wsgi:app"]