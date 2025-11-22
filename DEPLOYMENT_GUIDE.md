# Deployment Guide - Alapon Helpline CRM

## Table of Contents
1. [Infrastructure Overview](#infrastructure-overview)
2. [Remote Access Setup](#remote-access-setup)
3. [Server Preparation](#server-preparation)
4. [Application Deployment](#application-deployment)
5. [Database Setup](#database-setup)
6. [Production Configuration](#production-configuration)
7. [Security Hardening](#security-hardening)
8. [Maintenance & Monitoring](#maintenance--monitoring)

---

## Infrastructure Overview

### Network Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Your Local Computer                          │
│                                                                 │
│  Install RustDesk Client → https://rustdesk.com/                │
└────────────────────────┬────────────────────────────────────────┘
                         │ RustDesk Connection
                         │ ID: 286 942 075
                         │ Password: 1qaz@WSX
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              Debian 13 Desktop (Remote Desktop)                 │
│                                                                 │
│  User: root                                                     │
│  Password: fghjjhgf                                             │
│                                                                 │
│  Tools Available: PuTTY, SSH Client                             │
└────────────────────────┬────────────────────────────────────────┘
                         │ SSH Connection
                         │ IP: 192.167.16.211
                         │ User: cwfd
                         │ Password: 1qaz
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              Ubuntu Server (Production Server)                  │
│                                                                 │
│  IP: 192.167.16.211                                             │
│  User: cwfd                                                     │
│  Password: 1qaz                                                 │
│                                                                 │
│  Services to Deploy:                                            │
│  • MariaDB (Database)                                           │
│  • FastAPI Backend (Python)                                     │
│  • Nginx (Web Server)                                           │
│  • Vue.js Frontend                                              │
└─────────────────────────────────────────────────────────────────┘
```

---

## Remote Access Setup

### Step 1: Install RustDesk on Your Computer

**For Windows:**
```
1. Go to https://rustdesk.com/
2. Click "Download" button
3. Download "RustDesk-x.x.x-x86_64.exe"
4. Run the installer
5. Follow installation wizard
6. Launch RustDesk
```

**For macOS:**
```
1. Go to https://rustdesk.com/
2. Click "Download" button
3. Download "rustdesk-x.x.x.dmg"
4. Open DMG file
5. Drag RustDesk to Applications
6. Launch RustDesk from Applications
```

**For Linux:**
```bash
# Ubuntu/Debian
wget https://github.com/rustdesk/rustdesk/releases/download/1.2.3/rustdesk-1.2.3-x86_64.deb
sudo dpkg -i rustdesk-1.2.3-x86_64.deb

# Or use AppImage
wget https://github.com/rustdesk/rustdesk/releases/download/1.2.3/rustdesk-1.2.3-x86_64.AppImage
chmod +x rustdesk-1.2.3-x86_64.AppImage
./rustdesk-1.2.3-x86_64.AppImage
```

### Step 2: Connect to Debian Desktop

```
1. Open RustDesk application

2. In "Remote Desktop ID" field, enter:
   286 942 075

3. Click "Connect"

4. When prompted for password, enter:
   1qaz@WSX

5. You should now see the Debian 13 Desktop
```

**Connection Tips:**
- For better performance, adjust display quality in RustDesk settings
- Use fullscreen mode for easier work (F11)
- Enable clipboard sharing for copy-paste between machines

### Step 3: Access Ubuntu Server from Debian Desktop

**Option A: Using PuTTY (if GUI preferred)**

```
1. Open PuTTY on Debian Desktop

2. In "Host Name" field, enter:
   192.167.16.211

3. Port: 22 (default)

4. Connection type: SSH

5. Click "Open"

6. Accept security key (first time only)

7. Login as: cwfd

8. Password: 1qaz

9. You're now connected to Ubuntu Server!
```

**Option B: Using Terminal/SSH (recommended)**

```bash
# Open terminal on Debian Desktop

# Connect to Ubuntu Server
ssh cwfd@192.167.16.211

# Enter password when prompted: 1qaz

# You should see Ubuntu Server prompt
cwfd@ubuntu-server:~$
```

---

## Server Preparation

### Initial Server Setup

**All commands below are run on Ubuntu Server (192.167.16.211)**

#### 1. Update System

```bash
# Update package list
sudo apt update

# Upgrade installed packages
sudo apt upgrade -y

# Install essential tools
sudo apt install -y curl wget git vim nano htop net-tools
```

#### 2. Create Application Directory

```bash
# Create directory for application
sudo mkdir -p /var/www/crm

# Change ownership to current user
sudo chown -R cwfd:cwfd /var/www/crm

# Navigate to directory
cd /var/www/crm
```

#### 3. Install Docker & Docker Compose

**Why Docker?** Easier deployment, consistent environment, simplified management

```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Add current user to docker group (to run without sudo)
sudo usermod -aG docker cwfd

# IMPORTANT: Log out and log back in for group change to take effect
exit
# Then reconnect: ssh cwfd@192.167.16.211

# Verify Docker installation
docker --version
# Expected output: Docker version 24.x.x, build...

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.23.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose

# Make it executable
sudo chmod +x /usr/local/bin/docker-compose

# Verify installation
docker-compose --version
# Expected output: Docker Compose version v2.23.0
```

#### Alternative: Install Without Docker

If you prefer traditional installation:

```bash
# Install Python 3.11
sudo apt install -y python3.11 python3.11-venv python3-pip

# Install Node.js 20.x (for frontend)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Install pnpm
npm install -g pnpm

# Install MariaDB
sudo apt install -y mariadb-server mariadb-client

# Install Nginx
sudo apt install -y nginx
```

---

## Application Deployment

### Method 1: Deploy with Docker (Recommended)

#### Step 1: Clone Repository

```bash
# Navigate to application directory
cd /var/www/crm

# Clone your repository
# Option A: If you have the code on Debian Desktop, copy it
# On Debian Desktop:
cd /path/to/your/project
tar -czf py-crm.tar.gz "python Crm last update  (3)/py-crm"

# Transfer to Ubuntu Server
scp py-crm.tar.gz cwfd@192.167.16.211:/var/www/crm/

# On Ubuntu Server:
cd /var/www/crm
tar -xzf py-crm.tar.gz
mv "python Crm last update  (3)/py-crm"/* .
rmdir "python Crm last update  (3)/py-crm"

# Option B: If code is in Git repository
git clone <your-repository-url> .
```

#### Step 2: Create Environment File

```bash
# Create backend environment file
cd /var/www/crm/backend
nano .env
```

**Add the following configuration:**

```env
# Database Configuration
MYSQL_USER=lv_user
MYSQL_PASSWORD=SecurePassword123!
MYSQL_HOST=mariadb
MYSQL_PORT=3306
MYSQL_DB=lv_db

# JWT Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production-use-long-random-string
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7

# Application
DEBUG=False
ENVIRONMENT=production
```

**Generate a secure SECRET_KEY:**

```bash
# Generate random secret key
python3 -c "import secrets; print(secrets.token_urlsafe(64))"
# Copy the output and use it as SECRET_KEY
```

#### Step 3: Update Docker Compose for Production

```bash
cd /var/www/crm
nano docker-compose.yml
```

**Modify for production:**

```yaml
services:
  server:
    build: 
      context: .
      dockerfile: dockerfiles/python.dockerfile
    volumes:
      - './backend:/app'
    env_file:
      - ./backend/.env
    depends_on:
      - mariadb
    ports:
      - "8000:8000"
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
    restart: unless-stopped
  
  mariadb:
    image: mariadb:11.1
    environment:
      - MARIADB_ROOT_PASSWORD=RootPassword123!
      - MARIADB_DATABASE=lv_db
      - MARIADB_USER=lv_user
      - MARIADB_PASSWORD=SecurePassword123!
    volumes:
      - './db:/var/lib/mysql'
    restart: unless-stopped
    ports:
      - "3306:3306"

  phpmyadmin:
    image: phpmyadmin:latest
    environment:
      - PMA_HOST=mariadb
      - PMA_PORT=3306
      - PMA_ARBITRARY=1
    ports:
      - "8082:80"
    depends_on:
      - mariadb
    restart: unless-stopped

  frontend:
    image: nginx:alpine
    volumes:
      - ./front/dist:/usr/share/nginx/html
      - './nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro'
    ports:
      - "80:80"
    restart: unless-stopped
    depends_on:
      - server
```

#### Step 4: Build Frontend for Production

```bash
cd /var/www/crm/front

# Install dependencies
pnpm install

# Create production environment file
nano .env.production
```

**Add:**

```env
VITE_API_URL=http://192.167.16.211:8000
VITE_API_SITE_TITLE=Alapon Helpline CRM
VITE_API_SITE_DESC=Mental Health Helpline Management System
```

**Build for production:**

```bash
# Build the frontend
pnpm build

# The build output will be in ./dist directory
# This will be served by Nginx
```

#### Step 5: Configure Nginx

```bash
cd /var/www/crm/nginx
nano nginx.conf
```

**Production Nginx configuration:**

```nginx
server {
    listen 80;
    server_name 192.167.16.211;  # Change to your domain if you have one

    # Frontend
    location / {
        root /usr/share/nginx/html;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /auth {
        proxy_pass http://server:8000/auth;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /post {
        proxy_pass http://server:8000/post;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /districts {
        proxy_pass http://server:8000/districts;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /thanas {
        proxy_pass http://server:8000/thanas;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /camps {
        proxy_pass http://server:8000/camps;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /referrals {
        proxy_pass http://server:8000/referrals;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /users {
        proxy_pass http://server:8000/users;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /groups {
        proxy_pass http://server:8000/groups;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /callerinfos {
        proxy_pass http://server:8000/callerinfos;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # API documentation
    location /docs {
        proxy_pass http://server:8000/docs;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # Static files
    location /assets {
        root /usr/share/nginx/html;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

#### Step 6: Start Application

```bash
cd /var/www/crm

# Build and start all containers
docker-compose up -d --build

# Check if containers are running
docker-compose ps

# Expected output:
# NAME                STATUS              PORTS
# crm-server-1        Up 2 minutes        0.0.0.0:8000->8000/tcp
# crm-mariadb-1       Up 2 minutes        0.0.0.0:3306->3306/tcp
# crm-phpmyadmin-1    Up 2 minutes        0.0.0.0:8082->80/tcp
# crm-frontend-1      Up 2 minutes        0.0.0.0:80->80/tcp

# View logs
docker-compose logs -f

# To stop logs, press Ctrl+C
```

#### Step 7: Import Database (if you have existing data)

```bash
# Copy SQL file to server
# On Debian Desktop:
scp /path/to/gbcrm.sql cwfd@192.167.16.211:/var/www/crm/db/

# On Ubuntu Server:
cd /var/www/crm

# Import to database
docker exec -i crm-mariadb-1 mysql -u lv_user -pSecurePassword123! lv_db < db/gbcrm.sql

# Verify import
docker exec -it crm-mariadb-1 mysql -u lv_user -pSecurePassword123! lv_db -e "SHOW TABLES;"
```

#### Step 8: Create First Admin User

```bash
# Access the server container
docker exec -it crm-server-1 bash

# Inside container, create Python script
cat > create_admin.py << 'EOF'
from app.database import SessionLocal
from app.models import Users
from app.auth_utils import get_password_hash
from datetime import datetime

db = SessionLocal()

admin_user = Users(
    email="admin@alapon.org",
    password=get_password_hash("Admin@123"),
    first_name="Admin",
    last_name="User",
    activated=1,
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow()
)

db.add(admin_user)
db.commit()
print("Admin user created successfully!")
print("Email: admin@alapon.org")
print("Password: Admin@123")
db.close()
EOF

# Run the script
python create_admin.py

# Exit container
exit
```

---

### Method 2: Deploy Without Docker

#### Step 1: Setup Python Virtual Environment

```bash
cd /var/www/crm/backend

# Create virtual environment
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Step 2: Setup Database

```bash
# Secure MariaDB installation
sudo mysql_secure_installation
# Follow prompts, set root password

# Login to MariaDB
sudo mysql -u root -p

# Create database and user
CREATE DATABASE lv_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'lv_user'@'localhost' IDENTIFIED BY 'SecurePassword123!';
GRANT ALL PRIVILEGES ON lv_db.* TO 'lv_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;

# Import data (if you have SQL file)
mysql -u lv_user -p lv_db < /var/www/crm/db/gbcrm.sql
```

#### Step 3: Configure Environment

```bash
cd /var/www/crm/backend
nano .env
```

**Update for non-Docker:**

```env
MYSQL_USER=lv_user
MYSQL_PASSWORD=SecurePassword123!
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=lv_db

SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7
```

#### Step 4: Setup Systemd Service for Backend

```bash
sudo nano /etc/systemd/system/crm-backend.service
```

**Add:**

```ini
[Unit]
Description=Alapon CRM Backend
After=network.target mariadb.service

[Service]
Type=simple
User=cwfd
WorkingDirectory=/var/www/crm/backend
Environment="PATH=/var/www/crm/backend/venv/bin"
ExecStart=/var/www/crm/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always

[Install]
WantedBy=multi-user.target
```

**Enable and start service:**

```bash
sudo systemctl daemon-reload
sudo systemctl enable crm-backend
sudo systemctl start crm-backend
sudo systemctl status crm-backend
```

#### Step 5: Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/crm
```

**Add:**

```nginx
server {
    listen 80;
    server_name 192.167.16.211;

    # Frontend
    location / {
        root /var/www/crm/front/dist;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location ~ ^/(auth|post|districts|thanas|camps|referrals|users|groups|callerinfos|docs) {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Static files with caching
    location /assets {
        root /var/www/crm/front/dist;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

**Enable site:**

```bash
sudo ln -s /etc/nginx/sites-available/crm /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## Production Configuration

### 1. Firewall Setup

```bash
# Install UFW (if not installed)
sudo apt install -y ufw

# Allow SSH (important!)
sudo ufw allow 22/tcp

# Allow HTTP
sudo ufw allow 80/tcp

# Allow HTTPS (for future SSL)
sudo ufw allow 443/tcp

# Allow backend port (only if accessing directly)
# sudo ufw allow 8000/tcp

# Enable firewall
sudo ufw enable

# Check status
sudo ufw status
```

### 2. SSL Certificate (HTTPS) - Optional but Recommended

**If you have a domain name:**

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Get certificate (replace with your domain)
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Certificate will auto-renew
# Test renewal
sudo certbot renew --dry-run
```

**Update Nginx configuration for SSL:**

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Rest of your configuration...
}
```

### 3. Database Backup Automation

```bash
# Create backup directory
sudo mkdir -p /var/backups/crm
sudo chown cwfd:cwfd /var/backups/crm

# Create backup script
nano ~/backup_crm.sh
```

**Add:**

```bash
#!/bin/bash

BACKUP_DIR="/var/backups/crm"
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="lv_db"
DB_USER="lv_user"
DB_PASS="SecurePassword123!"

# For Docker:
docker exec crm-mariadb-1 mysqldump -u $DB_USER -p$DB_PASS $DB_NAME > $BACKUP_DIR/crm_backup_$DATE.sql

# For non-Docker:
# mysqldump -u $DB_USER -p$DB_PASS $DB_NAME > $BACKUP_DIR/crm_backup_$DATE.sql

# Compress
gzip $BACKUP_DIR/crm_backup_$DATE.sql

# Delete backups older than 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete

echo "Backup completed: crm_backup_$DATE.sql.gz"
```

**Make executable and schedule:**

```bash
chmod +x ~/backup_crm.sh

# Add to crontab (daily at 2 AM)
crontab -e

# Add this line:
0 2 * * * /home/cwfd/backup_crm.sh >> /var/log/crm_backup.log 2>&1
```

### 4. Log Rotation

```bash
sudo nano /etc/logrotate.d/crm
```

**Add:**

```
/var/log/crm/*.log {
    daily
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 cwfd cwfd
    sharedscripts
}
```

---

## Security Hardening

### 1. Change Default Passwords

**Change user password:**

```bash
# Change cwfd password
passwd

# Follow prompts to set new strong password
```

**Change MariaDB root password:**

```bash
# For Docker
docker exec -it crm-mariadb-1 mysql -u root -p

# Inside MariaDB
ALTER USER 'root'@'%' IDENTIFIED BY 'NewStrongRootPassword!';
FLUSH PRIVILEGES;
EXIT;
```

### 2. Disable Root SSH Login

```bash
sudo nano /etc/ssh/sshd_config
```

**Change:**

```
PermitRootLogin no
PasswordAuthentication yes  # or 'no' if using SSH keys
```

**Restart SSH:**

```bash
sudo systemctl restart sshd
```

### 3. Setup Fail2Ban (Brute Force Protection)

```bash
# Install Fail2Ban
sudo apt install -y fail2ban

# Create local configuration
sudo cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local

# Edit configuration
sudo nano /etc/fail2ban/jail.local
```

**Enable SSH protection:**

```ini
[sshd]
enabled = true
port = 22
filter = sshd
logpath = /var/log/auth.log
maxretry = 3
bantime = 3600
```

**Start Fail2Ban:**

```bash
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
sudo fail2ban-client status
```

### 4. Regular Updates

```bash
# Create update script
nano ~/update_system.sh
```

**Add:**

```bash
#!/bin/bash

echo "Updating system..."
sudo apt update
sudo apt upgrade -y
sudo apt autoremove -y
sudo apt autoclean

echo "Update completed on $(date)" >> /var/log/system_updates.log
```

**Make executable and schedule:**

```bash
chmod +x ~/update_system.sh

# Add to crontab (weekly on Sunday at 3 AM)
crontab -e

# Add:
0 3 * * 0 /home/cwfd/update_system.sh
```

---

## Maintenance & Monitoring

### Daily Checks

**1. Check Service Status:**

```bash
# For Docker
docker-compose ps

# For systemd
sudo systemctl status crm-backend
sudo systemctl status nginx
sudo systemctl status mariadb
```

**2. Check Logs:**

```bash
# Docker logs
docker-compose logs --tail=50 server

# Systemd logs
sudo journalctl -u crm-backend -n 50

# Nginx logs
sudo tail -f /var/log/nginx/error.log
```

**3. Check Disk Space:**

```bash
df -h

# If running low, clean up:
docker system prune -a  # For Docker
sudo apt autoremove
sudo apt autoclean
```

### Monitoring Script

**Create monitoring script:**

```bash
nano ~/monitor_crm.sh
```

**Add:**

```bash
#!/bin/bash

echo "=== CRM System Status ===" 
echo "Date: $(date)"
echo ""

echo "--- Disk Usage ---"
df -h | grep -E '^/dev/'
echo ""

echo "--- Memory Usage ---"
free -h
echo ""

echo "--- CPU Usage ---"
top -bn1 | grep "Cpu(s)"
echo ""

echo "--- Docker Containers (if using Docker) ---"
docker-compose ps
echo ""

echo "--- Backend Service ---"
curl -s http://localhost:8000/docs > /dev/null && echo "✓ Backend is UP" || echo "✗ Backend is DOWN"
echo ""

echo "--- Frontend ---"
curl -s http://localhost/ > /dev/null && echo "✓ Frontend is UP" || echo "✗ Frontend is DOWN"
echo ""

echo "--- Database ---"
docker exec crm-mariadb-1 mysqladmin ping -u lv_user -pSecurePassword123! > /dev/null 2>&1 && echo "✓ Database is UP" || echo "✗ Database is DOWN"
```

**Make executable and schedule:**

```bash
chmod +x ~/monitor_crm.sh

# Run hourly and log
crontab -e

# Add:
0 * * * * /home/cwfd/monitor_crm.sh >> /var/log/crm_monitor.log 2>&1
```

### Troubleshooting Common Issues

#### Issue 1: Can't connect to application

```bash
# Check if services are running
docker-compose ps

# Check logs
docker-compose logs

# Restart services
docker-compose restart

# Check firewall
sudo ufw status

# Check if port is listening
sudo netstat -tlnp | grep 80
```

#### Issue 2: Database connection error

```bash
# Check if database is running
docker exec -it crm-mariadb-1 mysql -u lv_user -p

# Check database logs
docker logs crm-mariadb-1

# Verify environment variables
cat backend/.env
```

#### Issue 3: Frontend not loading

```bash
# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Verify build exists
ls -la /var/www/crm/front/dist

# Rebuild frontend
cd /var/www/crm/front
pnpm build

# Restart frontend container
docker-compose restart frontend
```

---

## Quick Reference Commands

### Docker Commands

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# Restart specific service
docker-compose restart server

# View logs
docker-compose logs -f server

# Execute command in container
docker exec -it crm-server-1 bash

# Rebuild and restart
docker-compose up -d --build
```

### Service Management (Non-Docker)

```bash
# Restart backend
sudo systemctl restart crm-backend

# Restart Nginx
sudo systemctl restart nginx

# Restart MariaDB
sudo systemctl restart mariadb

# View logs
sudo journalctl -u crm-backend -f
```

### Database Operations

```bash
# Backup database
docker exec crm-mariadb-1 mysqldump -u lv_user -pSecurePassword123! lv_db > backup.sql

# Restore database
docker exec -i crm-mariadb-1 mysql -u lv_user -pSecurePassword123! lv_db < backup.sql

# Access database
docker exec -it crm-mariadb-1 mysql -u lv_user -p lv_db
```

---

## Access URLs

After deployment, access the application at:

```
Frontend (Main Application):
http://192.167.16.211/

Backend API Documentation:
http://192.167.16.211:8000/docs

Database Admin (phpMyAdmin):
http://192.167.16.211:8082/

Login Credentials:
Default admin: admin@alapon.org / Admin@123
(Change immediately after first login!)
```

---

## Post-Deployment Checklist

```
☐ Application accessible via browser
☐ Can login with admin credentials
☐ Can create a test caller record
☐ Can generate a report
☐ Database backup configured
☐ Firewall enabled
☐ Default passwords changed
☐ SSL certificate installed (if domain available)
☐ Monitoring script running
☐ Team trained on accessing system
☐ Documentation shared with team
☐ Support contacts documented
```

---

## Support & Maintenance

### Regular Maintenance Tasks

**Daily:**
- Monitor system logs
- Check service status
- Verify backups

**Weekly:**
- Review disk space
- Check error logs
- Review user activity

**Monthly:**
- Apply security updates
- Review and optimize database
- Generate usage reports
- Test backup restoration
- Review firewall rules

### Getting Help

**For technical issues:**
1. Check logs first
2. Review this documentation
3. Search for error messages online
4. Contact system administrator

**For application issues:**
1. Check DOCUMENTATION.md
2. Check CALL_CENTER_WORKFLOW.md
3. Contact helpline supervisor
4. Submit support ticket

---

**Document Version:** 1.0  
**Last Updated:** November 2025  
**Target Infrastructure:** RustDesk → Debian 13 → Ubuntu Server  
**Deployment Status:** Ready for Production

