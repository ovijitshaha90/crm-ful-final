# Deployment Checklist - Alapon CRM

> Complete checklist to ensure successful deployment

---

## 📋 Pre-Deployment Checklist

### Infrastructure Requirements

- [ ] RustDesk installed on local computer
- [ ] Can access Debian 13 Desktop (ID: 286 942 075)
- [ ] Can SSH to Ubuntu Server (192.167.16.211)
- [ ] Server has at least 4GB RAM
- [ ] Server has at least 20GB free disk space
- [ ] Server has stable internet connection

### Software Requirements

- [ ] Docker 24.x or higher installed
- [ ] Docker Compose v2.x or higher installed
- [ ] Node.js 20.x or higher installed (for building frontend)
- [ ] pnpm package manager installed
- [ ] Git installed (if deploying from repository)

### Access Credentials Documented

- [ ] RustDesk connection details saved
- [ ] Ubuntu Server SSH credentials saved
- [ ] Database passwords decided and documented
- [ ] JWT secret key generated
- [ ] Admin user credentials decided

---

## 🏗️ Deployment Process Checklist

### Phase 1: System Preparation

- [ ] Connected to Ubuntu Server successfully
- [ ] System packages updated (`sudo apt update && sudo apt upgrade`)
- [ ] Essential tools installed (curl, wget, git, vim, htop)
- [ ] Application directory created (`/var/www/crm`)
- [ ] Correct permissions set on application directory

### Phase 2: Docker Setup

- [ ] Docker installed and running
- [ ] Current user added to docker group
- [ ] Docker Compose installed
- [ ] Verified Docker works without sudo
- [ ] Tested Docker with hello-world image

### Phase 3: Application Files

- [ ] Application code transferred to server
- [ ] Files extracted to `/var/www/crm`
- [ ] Directory structure verified
- [ ] All required files present (backend/, front/, docker-compose.yml, etc.)

### Phase 4: Configuration

#### Backend Configuration
- [ ] Created `/var/www/crm/backend/.env` file
- [ ] Set database credentials
- [ ] Generated and set SECRET_KEY (64+ characters)
- [ ] Set ACCESS_TOKEN_EXPIRE_MINUTES
- [ ] Set REFRESH_TOKEN_EXPIRE_DAYS
- [ ] Set DEBUG=False
- [ ] Set ENVIRONMENT=production

#### Frontend Configuration
- [ ] Frontend dependencies installed (`pnpm install`)
- [ ] Created `.env.production` with correct API URL
- [ ] Built frontend for production (`pnpm build`)
- [ ] Verified `dist/` directory exists and contains files

#### Nginx Configuration
- [ ] Reviewed `nginx/nginx.conf`
- [ ] Updated server_name if using domain
- [ ] Verified proxy settings for backend routes
- [ ] Configured static file serving

#### Docker Compose Configuration
- [ ] Updated `docker-compose.yml` for production
- [ ] Set restart policies to `unless-stopped`
- [ ] Configured environment variables
- [ ] Set correct port mappings
- [ ] Configured volume mounts

### Phase 5: Database Setup

- [ ] MariaDB container started successfully
- [ ] Database created (`lv_db`)
- [ ] Database user created with correct permissions
- [ ] Initial schema imported (if applicable)
- [ ] Database accessible from backend container
- [ ] Verified tables exist

### Phase 6: Application Deployment

- [ ] All containers built successfully
- [ ] All containers started successfully
- [ ] Backend container running and healthy
- [ ] Frontend container running and healthy
- [ ] Database container running and healthy
- [ ] No errors in container logs
- [ ] Containers restart automatically (tested)

### Phase 7: Initial Data Setup

- [ ] Admin user created
- [ ] Admin user can login
- [ ] Created initial districts
- [ ] Created initial thanas
- [ ] Created initial camps (if applicable)
- [ ] Created initial referral centers (sample data)
- [ ] Created resource categories
- [ ] Created sample resource post

---

## 🔒 Security Checklist

### System Security

- [ ] Changed default server password (cwfd user)
- [ ] SSH root login disabled
- [ ] UFW firewall enabled
- [ ] Only necessary ports open (22, 80, 443)
- [ ] fail2ban installed and configured
- [ ] fail2ban protecting SSH
- [ ] Automatic security updates configured

### Application Security

- [ ] Strong database passwords set
- [ ] Secure JWT secret key (64+ random characters)
- [ ] Admin password changed from default
- [ ] CORS properly configured
- [ ] Only allowed origins in CORS list
- [ ] API rate limiting considered (future enhancement)
- [ ] SQL injection protection (via ORM)
- [ ] XSS protection enabled

### SSL/TLS (If applicable)

- [ ] Domain name configured (if using)
- [ ] SSL certificate obtained
- [ ] HTTPS enabled
- [ ] HTTP redirects to HTTPS
- [ ] Certificate auto-renewal configured
- [ ] Tested HTTPS connection

---

## 🧪 Testing Checklist

### Connectivity Tests

- [ ] Can access frontend at http://192.167.16.211/
- [ ] Can access API docs at http://192.167.16.211:8000/docs
- [ ] Can access phpMyAdmin at http://192.167.16.211:8082/
- [ ] Frontend loads without errors
- [ ] No 404 errors in browser console
- [ ] No CORS errors in browser console

### Authentication Tests

- [ ] Can login with admin credentials
- [ ] Invalid credentials are rejected
- [ ] JWT token is stored in localStorage
- [ ] Token is sent with API requests
- [ ] Can logout successfully
- [ ] Redirect to login when not authenticated

### Functionality Tests

#### Caller Information
- [ ] Can create new caller record
- [ ] Can edit existing caller record
- [ ] Can view caller list
- [ ] Can search/filter callers
- [ ] Can delete caller record (if permission)
- [ ] Pagination works correctly
- [ ] Age category auto-calculated correctly
- [ ] Nationality-based fields work (thana vs camp)

#### Geographic Data
- [ ] Can create district
- [ ] Can edit district
- [ ] Can view districts list
- [ ] Can create thana
- [ ] Can edit thana
- [ ] Can create camp
- [ ] Can edit camp
- [ ] Dropdown filters work

#### Referrals
- [ ] Can create referral center
- [ ] Can edit referral center
- [ ] Can view referrals list
- [ ] Can search referrals

#### Resources
- [ ] Can create category
- [ ] Can create post/resource
- [ ] Rich text editor works
- [ ] Can view resources
- [ ] Can edit resources

#### Users & Groups
- [ ] Can create new user (admin only)
- [ ] Can assign user to group
- [ ] Can set permissions
- [ ] Can deactivate user
- [ ] Group permissions work correctly

#### Reports
- [ ] Can filter by date range
- [ ] Can filter by month
- [ ] Can filter by district
- [ ] Can filter by nationality
- [ ] Can export to CSV
- [ ] CSV contains correct data
- [ ] Summary report generates correctly
- [ ] Location report works

### Performance Tests

- [ ] Page loads in reasonable time (<3 seconds)
- [ ] API responses are fast (<1 second)
- [ ] Large datasets paginate properly
- [ ] CSV export works for large datasets
- [ ] No memory leaks visible
- [ ] Database queries are optimized

---

## 📊 Monitoring Setup Checklist

### Logging

- [ ] Docker logs accessible
- [ ] Backend logs reviewed for errors
- [ ] Nginx logs accessible
- [ ] Database logs accessible
- [ ] Log rotation configured
- [ ] Disk space for logs allocated

### Backup System

- [ ] Backup directory created (`/var/backups/crm`)
- [ ] Backup script created and tested
- [ ] Backup cron job configured
- [ ] Backups running automatically (daily)
- [ ] Backup retention policy set (30 days)
- [ ] Offsite backup configured (recommended)
- [ ] Restore procedure tested

### Monitoring

- [ ] System monitoring script created
- [ ] Monitoring cron job configured
- [ ] Health check endpoint working
- [ ] Alert system considered (email/SMS)
- [ ] Disk space monitoring active
- [ ] Memory usage monitoring active
- [ ] CPU usage monitoring active

---

## 📚 Documentation Checklist

### User Documentation

- [ ] README.md reviewed with team
- [ ] CALL_CENTER_WORKFLOW.md shared with counselors
- [ ] SOPs printed and accessible
- [ ] Quick reference guide created
- [ ] FAQ document started
- [ ] Video tutorials recorded (optional)

### Technical Documentation

- [ ] DOCUMENTATION.md available to IT staff
- [ ] DEPLOYMENT_GUIDE.md saved for reference
- [ ] Server credentials documented securely
- [ ] Network diagram created
- [ ] Disaster recovery plan documented
- [ ] Contact information for support documented

### Training Materials

- [ ] Training schedule created
- [ ] User accounts for training created
- [ ] Test data in system for practice
- [ ] Training environment available (optional)
- [ ] Training completion tracking method

---

## 👥 Training Checklist

### Administrator Training

- [ ] System overview provided
- [ ] User management demonstrated
- [ ] Group and permissions explained
- [ ] Report generation taught
- [ ] Backup/restore procedure explained
- [ ] Troubleshooting basics covered
- [ ] Support contacts provided

### Counselor Training

- [ ] System navigation demonstrated
- [ ] Call workflow explained
- [ ] Data entry practiced
- [ ] Required vs optional fields explained
- [ ] Risk assessment guidelines reviewed
- [ ] Referral process demonstrated
- [ ] Report viewing taught
- [ ] Password security explained

### Supervisor Training

- [ ] Quality assurance process explained
- [ ] Data review procedures demonstrated
- [ ] Report generation taught
- [ ] Performance metrics explained
- [ ] User management basics covered
- [ ] Escalation procedures documented

---

## 🚀 Go-Live Checklist

### Pre-Launch (1 week before)

- [ ] All testing completed
- [ ] All users trained
- [ ] User accounts created
- [ ] Initial data loaded
- [ ] Backup system tested
- [ ] Support plan in place
- [ ] Communication sent to all staff

### Launch Day

- [ ] System status: All green
- [ ] Support team on standby
- [ ] Users begin using system
- [ ] Monitor logs closely
- [ ] Quick response to issues
- [ ] Document any problems
- [ ] Collect user feedback

### Post-Launch (First Week)

- [ ] Daily system checks
- [ ] Daily user support
- [ ] Review logs for errors
- [ ] Collect feedback from users
- [ ] Address any issues immediately
- [ ] Verify backups running
- [ ] Check data quality

---

## 📈 Optimization Checklist (Post-Launch)

### Week 1

- [ ] Review system performance
- [ ] Check for slow queries
- [ ] Review error logs
- [ ] Identify user pain points
- [ ] Plan quick fixes

### Month 1

- [ ] Analyze usage patterns
- [ ] Review data quality
- [ ] Gather user feedback
- [ ] Plan feature improvements
- [ ] Update documentation based on feedback
- [ ] Optimize database if needed
- [ ] Review security logs

### Quarter 1

- [ ] Comprehensive system review
- [ ] Performance optimization
- [ ] Feature enhancements
- [ ] Additional training if needed
- [ ] Update disaster recovery plan
- [ ] Review and update security measures

---

## ✅ Final Verification

Before marking deployment as complete:

```
System Status:
[ ] All services running
[ ] No critical errors in logs
[ ] Backups confirmed working
[ ] Monitoring confirmed working
[ ] Security measures in place

User Readiness:
[ ] Users trained
[ ] Documentation accessible
[ ] Support process clear
[ ] Feedback mechanism in place

Data Quality:
[ ] Initial data loaded correctly
[ ] Test records created and verified
[ ] Data validation working
[ ] Reports accurate

Performance:
[ ] Response times acceptable
[ ] No memory issues
[ ] No disk space issues
[ ] Database optimized

Compliance:
[ ] Data privacy measures in place
[ ] User access appropriate
[ ] Audit trail functional
[ ] Retention policy documented
```

---

## 🎉 Deployment Complete!

Once all items are checked:

1. ✅ Send go-live announcement
2. ✅ Document deployment date
3. ✅ Schedule first review meeting
4. ✅ Begin normal operations
5. ✅ Celebrate success! 🎊

---

## 📞 Support Contacts

Post-deployment support:

```
Technical Issues:
- System Administrator: [Contact]
- IT Support: [Contact]

Application Issues:
- Product Owner: [Contact]
- Training Coordinator: [Contact]

Emergency:
- On-call Support: [Contact]
- Escalation: [Contact]
```

---

## 📝 Sign-Off

### Deployment Team Sign-Off

```
Technical Lead: _________________ Date: _______
System Administrator: ___________ Date: _______
Database Administrator: _________ Date: _______
Security Officer: _______________ Date: _______
```

### Business Team Sign-Off

```
Program Manager: _______________ Date: _______
Operations Manager: ____________ Date: _______
Training Coordinator: __________ Date: _______
Quality Assurance: _____________ Date: _______
```

---

**Deployment Status:** ⬜ In Progress / ✅ Completed

**Deployment Date:** __________________

**Go-Live Date:** __________________

**Next Review Date:** __________________

---

**Use this checklist to ensure nothing is missed during deployment!**

**Good luck! 🚀**

