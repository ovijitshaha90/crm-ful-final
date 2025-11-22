# Quick Deployment Guide - Alapon CRM

> Fast track deployment to Ubuntu Server via RustDesk

---

## 🎯 Quick Access

### Step 1: Connect to Debian Desktop (2 minutes)

```
1. Download & install RustDesk: https://rustdesk.com/

2. Open RustDesk

3. Enter ID: 286 942 075

4. Click "Connect"

5. Enter Password: 1qaz@WSX

✅ You're now on Debian 13 Desktop
```

### Step 2: SSH to Ubuntu Server (1 minute)

```bash
# Open terminal on Debian Desktop

ssh cwfd@192.167.16.211

# Password: 1qaz

✅ You're now on Ubuntu Server
```

---

## 🚀 Deploy Application (30 minutes)

### Quick Deploy Script

Copy and paste this entire script on Ubuntu Server:

```bash
#!/bin/bash

echo "=== Alapon CRM Deployment Script ==="
echo ""

# 1. Update system
echo "Step 1: Updating system..."
sudo apt update && sudo apt upgrade -y

# 2. Install Docker
echo "Step 2: Installing Docker..."
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker cwfd

# 3. Install Docker Compose
echo "Step 3: Installing Docker Compose..."
sudo curl -L "https://github.com/docker/compose/releases/download/v2.23.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# 4. Create application directory
echo "Step 4: Creating application directory..."
sudo mkdir -p /var/www/crm
sudo chown -R cwfd:cwfd /var/www/crm
cd /var/www/crm

echo ""
echo "✅ Prerequisites installed!"
echo ""
echo "⚠️  IMPORTANT: Log out and log back in for Docker permissions"
echo ""
echo "Next steps:"
echo "1. Exit and reconnect: exit"
echo "2. Copy your application files to /var/www/crm"
echo "3. Follow the configuration steps below"

# Exit to apply group changes
exit
```

**Run it:**

```bash
# Copy the script to server
nano deploy.sh

# Paste the script above, save (Ctrl+O, Enter, Ctrl+X)

# Make executable
chmod +x deploy.sh

# Run it
./deploy.sh

# When done, exit and reconnect
exit
ssh cwfd@192.167.16.211
```

---

## 📦 Transfer Application Files

### Option 1: From Debian Desktop to Server

```bash
# On Debian Desktop, compress your project
cd "/path/to/python Crm last update  (3)"
tar -czf py-crm.tar.gz py-crm/

# Transfer to server
scp py-crm.tar.gz cwfd@192.167.16.211:/var/www/crm/

# On server, extract
cd /var/www/crm
tar -xzf py-crm.tar.gz
mv py-crm/* .
rm -rf py-crm py-crm.tar.gz
```

### Option 2: Direct from Git

```bash
cd /var/www/crm
git clone <your-repository-url> .
```

---

## ⚙️ Configure Application (5 minutes)

```bash
cd /var/www/crm/backend

# Create environment file
cat > .env << 'EOF'
MYSQL_USER=lv_user
MYSQL_PASSWORD=SecurePass2025!
MYSQL_HOST=mariadb
MYSQL_PORT=3306
MYSQL_DB=lv_db

SECRET_KEY=CHANGE_THIS_TO_RANDOM_STRING_64_CHARS_LONG_FOR_SECURITY
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7

DEBUG=False
ENVIRONMENT=production
EOF

# Generate secure secret key
echo "SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_urlsafe(64))')"

# Copy the generated key and replace in .env file
nano .env
# Update SECRET_KEY with generated value
```

---

## 🏗️ Build & Deploy (10 minutes)

```bash
cd /var/www/crm

# Build frontend
cd front
npm install -g pnpm
pnpm install
pnpm build

# Update docker-compose for production
cd /var/www/crm
nano docker-compose.yml
```

**Replace with this:**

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
      MARIADB_ROOT_PASSWORD: ${MYSQL_PASSWORD}
      MARIADB_DATABASE: ${MYSQL_DB}
      MARIADB_USER: ${MYSQL_USER}
      MARIADB_PASSWORD: ${MYSQL_PASSWORD}
    volumes:
      - './db:/var/lib/mysql'
    restart: unless-stopped
    ports:
      - "3306:3306"

  frontend:
    image: nginx:alpine
    volumes:
      - ./front/dist:/usr/share/nginx/html
      - './nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro'
    ports:
      - "80:80"
    restart: unless-stopped
```

**Start application:**

```bash
cd /var/www/crm
docker-compose up -d --build

# Wait 2-3 minutes for build

# Check status
docker-compose ps

# Should see 3 containers running
```

---

## 👤 Create Admin User (2 minutes)

```bash
# Create admin user script
docker exec -it crm-server-1 bash

# Inside container
cat > create_admin.py << 'EOF'
from app.database import SessionLocal
from app.models import Users
from app.auth_utils import get_password_hash
from datetime import datetime

db = SessionLocal()

admin = Users(
    email="admin@alapon.org",
    password=get_password_hash("Admin@123"),
    first_name="Admin",
    last_name="User",
    activated=1,
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow()
)

db.add(admin)
db.commit()
print("✅ Admin created: admin@alapon.org / Admin@123")
db.close()
EOF

python create_admin.py
exit
```

---

## 🔒 Security Setup (5 minutes)

```bash
# Setup firewall
sudo apt install -y ufw
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# Change default password
passwd
# Enter new strong password

# Install fail2ban
sudo apt install -y fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

---

## ✅ Verification Checklist

```bash
# 1. Check containers are running
docker-compose ps
# All should show "Up"

# 2. Test backend
curl http://localhost:8000/docs
# Should return HTML

# 3. Test frontend  
curl http://localhost/
# Should return HTML

# 4. Check logs for errors
docker-compose logs | grep -i error
# Should be minimal/no errors

# 5. Open in browser (from Debian Desktop)
# http://192.167.16.211/

# 6. Login
# Email: admin@alapon.org
# Password: Admin@123
```

---

## 🎉 Access Your Application

**From any browser on your network:**

```
Main Application:
http://192.167.16.211/

API Documentation:
http://192.167.16.211:8000/docs

Database Admin:
http://192.167.16.211:8082/
```

**Default Login:**
- Email: `admin@alapon.org`
- Password: `Admin@123`

**⚠️ CHANGE PASSWORD IMMEDIATELY AFTER FIRST LOGIN!**

---

## 🔄 Daily Operations

### Start/Stop Application

```bash
# Start
cd /var/www/crm
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart

# View logs
docker-compose logs -f
```

### Backup Database

```bash
# Create backup
cd /var/www/crm
docker exec crm-mariadb-1 mysqldump -u lv_user -pSecurePass2025! lv_db > backup_$(date +%Y%m%d).sql

# Compress it
gzip backup_$(date +%Y%m%d).sql

# Backups are in /var/www/crm/
```

### Update Application

```bash
cd /var/www/crm

# Pull latest code (if using git)
git pull

# Rebuild frontend
cd front
pnpm install
pnpm build

# Restart containers
cd /var/www/crm
docker-compose up -d --build
```

---

## 🆘 Troubleshooting

### Application Not Accessible

```bash
# Check services
docker-compose ps

# If any stopped, check logs
docker-compose logs server
docker-compose logs mariadb
docker-compose logs frontend

# Restart
docker-compose restart
```

### Database Connection Error

```bash
# Check database is running
docker-compose ps mariadb

# Check credentials
cat backend/.env

# Restart database
docker-compose restart mariadb
```

### Frontend Not Loading

```bash
# Check if built
ls -la front/dist/

# If empty, rebuild
cd front
pnpm build

# Restart frontend
cd ..
docker-compose restart frontend
```

### High Memory/CPU Usage

```bash
# Check resource usage
docker stats

# Check system resources
htop

# If needed, restart
docker-compose restart
```

---

## 📞 Quick Reference

### Important Paths

```
Application: /var/www/crm
Logs: /var/log/
Backups: /var/www/crm/backups/
Database: /var/www/crm/db/
Config: /var/www/crm/backend/.env
```

### Important Commands

```bash
# Access server
ssh cwfd@192.167.16.211

# Go to app directory
cd /var/www/crm

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Restart app
docker-compose restart

# Backup database
docker exec crm-mariadb-1 mysqldump -u lv_user -p lv_db > backup.sql
```

### Important URLs

```
Application: http://192.167.16.211/
API Docs: http://192.167.16.211:8000/docs
Database Admin: http://192.167.16.211:8082/
```

---

## 📚 Full Documentation

For complete details, see:

- **[README.md](./README.md)** - Project overview
- **[DOCUMENTATION.md](./DOCUMENTATION.md)** - Technical documentation
- **[CALL_CENTER_WORKFLOW.md](./CALL_CENTER_WORKFLOW.md)** - Operations manual
- **[CRM_STRATEGY_GUIDE.md](./CRM_STRATEGY_GUIDE.md)** - CRM strategy guide
- **[DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)** - Full deployment guide

---

## ✨ Next Steps

After deployment:

1. ✅ Login and change admin password
2. ✅ Create user accounts for counselors
3. ✅ Add districts, thanas, and camps
4. ✅ Add referral centers
5. ✅ Create resource categories
6. ✅ Train staff on system usage
7. ✅ Start recording calls!

---

**Estimated Total Time: 45-60 minutes**

**Need Help?** Check full documentation or contact system administrator.

**Good luck with your deployment! 🚀**

