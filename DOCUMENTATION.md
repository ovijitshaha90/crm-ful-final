# Alapon Helpline CRM - Complete Documentation

## Table of Contents
1. [System Overview](#system-overview)
2. [Architecture](#architecture)
3. [Features](#features)
4. [User Roles](#user-roles)
5. [API Documentation](#api-documentation)
6. [Database Schema](#database-schema)
7. [Security](#security)
8. [Troubleshooting](#troubleshooting)

---

## System Overview

### What is Alapon Helpline CRM?

The Alapon Helpline CRM is a specialized Customer Relationship Management system designed for mental health helpline services. It serves two primary groups:

1. **National Alapon**: Mental health helpline for Bangladeshi citizens
2. **Rohingya Alapon**: Mental health helpline for Rohingya refugee communities

### Purpose

- Track and manage helpline calls
- Record caller information and counseling details
- Maintain referral center database
- Generate reports and analytics
- Provide knowledge resources for counselors

### Technology Stack

**Backend:**
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- MariaDB (Database)
- JWT (Authentication)

**Frontend:**
- Vue 3 (JavaScript framework)
- TailwindCSS + DaisyUI (Styling)
- Pinia (State management)
- Axios (HTTP client)

---

## Architecture

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Client Browser                        │
│                      (Vue.js Frontend)                       │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTPS
                         │ Port 5173 (Dev) / 8080 (Prod)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                         │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Routes     │  │ Controllers  │  │ Middleware   │     │
│  │              │  │              │  │              │     │
│  │ - Auth       │  │ - Business   │  │ - CORS       │     │
│  │ - Caller     │  │   Logic      │  │ - Custom     │     │
│  │ - Reports    │  │              │  │   Response   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐                        │
│  │   Models     │  │   Schemas    │                        │
│  │ (SQLAlchemy) │  │  (Pydantic)  │                        │
│  └──────────────┘  └──────────────┘                        │
└────────────────────────┬────────────────────────────────────┘
                         │ PyMySQL
                         │ Port 3306
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      MariaDB Database                        │
│                                                              │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐             │
│  │ callerinfos│ │   users    │ │  districts │             │
│  └────────────┘ └────────────┘ └────────────┘             │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐             │
│  │   camps    │ │  referrals │ │   posts    │             │
│  └────────────┘ └────────────┘ └────────────┘             │
└─────────────────────────────────────────────────────────────┘
```

### Application Flow

1. **User Authentication**
   ```
   User Login → JWT Token Generation → Token Stored in localStorage
   → Token Sent with Each Request → Backend Validates Token
   ```

2. **Data Operations (CRUD)**
   ```
   Frontend Form → API Request (with JWT) → Backend Validation
   → Database Operation → Response to Frontend → UI Update
   ```

3. **Report Generation**
   ```
   User Selects Filters → API Request → Database Query
   → CSV Generation → File Download
   ```

---

## Features

### 1. Caller Information Management

**Core functionality for tracking helpline calls**

**Fields Captured:**
- **Demographics**: Name, Age, Sex, Marital Status
- **Location**: District, Thana (for National) / Camp (for Rohingya)
- **Contact**: Caller ID, Telephone Number
- **Medical History**: Current Medication, Therapeutic Services
- **Call Details**: 
  - Problem Description
  - Symptoms
  - Risk Assessment
  - Action Taken
  - Counseling Issues
  - Call Duration
  - Call Type
- **Referral Information**:
  - Service referred to
  - Reason for referral
  - Service center details
- **Quality Assurance**:
  - Data inputted by
  - Data verified by
  - Verification date
  - Counseling service rating

**Features:**
- Create new caller records
- Edit existing records
- Delete records
- Search and filter
- Pagination support

### 2. Reports & Analytics

**Available Reports:**

a) **Caller List Report**
   - Filterable by date range, month, district, nationality
   - Downloadable as CSV
   - Fields included: All caller information

b) **Summary Report**
   - Age and gender breakdown
   - Statistical analysis
   - Filterable by month, district, nationality

c) **Location Report**
   - Geographic distribution of calls
   - District-wise analysis
   - Camp-wise analysis (for Rohingya)

**Export Features:**
- CSV export with custom headers
- Separate formats for National vs Rohingya
- Filtered exports based on criteria

### 3. Geographic Data Management

**Districts Management:**
- Add/Edit/Delete districts
- Division-wise organization
- Used for National callers

**Thanas Management:**
- Sub-district management
- Linked to districts
- Used for National callers

**Camps Management:**
- Rohingya camp management
- Location tracking
- Used for Rohingya callers

### 4. Referral Center Management

**Features:**
- Maintain database of service centers
- Location-based organization
- Contact and address information
- District and Thana linkage

**Use Case:**
When a caller needs specialized help, counselors can:
1. Search for appropriate referral centers
2. Provide contact information to caller
3. Record referral in the system

### 5. Resources/Knowledge Base

**Post Management:**
- Create articles/resources
- Categorize content
- Rich text editor support
- Searchable database

**Use Case:**
- Training materials for new counselors
- Standard procedures
- Mental health information
- Best practices

### 6. User Management

**Features:**
- Create/Edit/Delete users
- Role-based access control
- Group management
- Permission assignment

**User Types:**
- Admin (full access)
- Counselor (call management)
- Data Entry (limited access)
- Viewer (read-only)

### 7. Groups & Permissions

**Group Management:**
- Create user groups
- Assign permissions
- Bulk user management

**Permission System:**
- Granular control
- Resource-based permissions
- Action-based restrictions (Create, Read, Update, Delete)

---

## User Roles

### Administrator
**Access Level:** Full system access

**Responsibilities:**
- User management
- System configuration
- Data oversight
- Report generation
- Quality assurance

**Capabilities:**
- Create/manage users
- Access all reports
- Modify system settings
- Manage referral centers
- Manage geographic data

### Counselor
**Access Level:** Call management and reporting

**Responsibilities:**
- Answer helpline calls
- Record caller information
- Provide counseling
- Refer to services
- Enter data accurately

**Capabilities:**
- Create caller records
- Edit own records
- View reports
- Access resources
- Search referral centers

### Data Entry Officer
**Access Level:** Data input only

**Responsibilities:**
- Enter caller information
- Data verification
- Data quality

**Capabilities:**
- Create caller records
- Edit pending records
- Limited reporting

### Supervisor
**Access Level:** Management and quality control

**Responsibilities:**
- Monitor counselor performance
- Verify data quality
- Generate reports
- Training oversight

**Capabilities:**
- View all records
- Generate reports
- Data verification
- Performance monitoring

---

## API Documentation

### Base URL
- Development: `http://localhost:8000`
- Production: `https://your-domain.com/api`

### Authentication

All authenticated endpoints require JWT token in header:
```
Authorization: Bearer <token>
```

### Endpoints

#### **Authentication**

**POST /auth/login**
```json
Request:
{
  "email": "user@example.com",
  "password": "password123"
}

Response:
{
  "status": "success",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "user": {
      "id": 1,
      "email": "user@example.com",
      "first_name": "John",
      "last_name": "Doe"
    }
  }
}
```

**POST /auth/register**
```json
Request:
{
  "email": "newuser@example.com",
  "password": "password123",
  "first_name": "Jane",
  "last_name": "Smith"
}
```

#### **Caller Information**

**GET /callerinfos**
- **Parameters:**
  - `page` (int): Page number (default: 1)
  - `limit` (int): Items per page (default: 10, max: 100)
  - `start_date` (string): Filter from date (YYYY-MM-DD)
  - `end_date` (string): Filter to date (YYYY-MM-DD)
  - `month` (string): Filter by month (YYYY-MM)
  - `district` (string): Filter by district
  - `nationality` (string): Filter by nationality (National/Rohingya)

**Response:**
```json
{
  "page": 1,
  "limit": 10,
  "total": 156,
  "pages": 16,
  "items": [
    {
      "id": 1,
      "caller_id": "CID001",
      "name": "John Doe",
      "age": 25,
      "sex": "Male",
      ...
    }
  ]
}
```

**GET /callerinfos/single/{id}**
- Returns single caller record

**POST /callerinfos**
```json
Request:
{
  "caller_id": "CID002",
  "telephone": "01712345678",
  "name": "Jane Smith",
  "age": 30,
  "sex": "Female",
  "district": "Dhaka",
  "nationality": "National",
  "thana": "Mohammadpur",
  ...
}
```

**PUT /callerinfos/{id}**
- Update existing caller record

**DELETE /callerinfos/{id}**
- Delete caller record

**GET /callerinfos/download**
- Download caller data as CSV
- Same filter parameters as list endpoint

**GET /callerinfos/download-summary**
- Download summary report as CSV
- Parameters: month, district, nationality

#### **Districts**

**GET /districts**
- List all districts with pagination

**POST /districts**
```json
{
  "name": "Dhaka",
  "division": "Dhaka"
}
```

**PUT /districts/{id}**
**DELETE /districts/{id}**

#### **Thanas**

**GET /thanas**
**POST /thanas**
```json
{
  "name": "Mohammadpur",
  "district_id": 1
}
```

#### **Camps**

**GET /camps**
**POST /camps**
```json
{
  "name": "Camp-1",
  "district_id": 2,
  "district_name": "Cox's Bazar"
}
```

#### **Referrals**

**GET /referrals**
**POST /referrals**
```json
{
  "name": "Mental Health Center",
  "address": "123 Main Street",
  "district_id": 1,
  "district_name": "Dhaka",
  "thana_id": 1,
  "thana_name": "Mohammadpur"
}
```

#### **Users**

**GET /users** (Admin only)
**POST /users**
```json
{
  "email": "counselor@example.com",
  "password": "password123",
  "first_name": "Sarah",
  "last_name": "Johnson",
  "activated": 1,
  "group": [2]
}
```

**PUT /users/{id}**
**DELETE /users/{id}**

#### **Groups**

**GET /groups**
**POST /groups**
```json
{
  "name": "Counselors",
  "permissions": {
    "callerinfos": ["create", "read", "update"],
    "reports": ["read"]
  }
}
```

---

## Database Schema

### Key Tables

#### `callerinfos`
```sql
CREATE TABLE callerinfos (
  id INT PRIMARY KEY AUTO_INCREMENT,
  caller_id VARCHAR(255) NOT NULL,
  telephone VARCHAR(255) NOT NULL,
  name VARCHAR(255) NOT NULL,
  age INT NOT NULL,
  age_category VARCHAR(255) NOT NULL,
  sex VARCHAR(255) NOT NULL,
  district VARCHAR(255) NOT NULL,
  thana VARCHAR(255),
  camp VARCHAR(255),
  nationality VARCHAR(255),
  medication VARCHAR(255),
  medication_details VARCHAR(255),
  therapeutics_service VARCHAR(255),
  therapeutics_service_details VARCHAR(255),
  problem_description VARCHAR(255),
  symptom VARCHAR(255),
  action_taken VARCHAR(255),
  risk_assessment VARCHAR(255),
  issue_of_counseling VARCHAR(255),
  reffred_service VARCHAR(255),
  reason_for_reffred VARCHAR(255),
  service_center_name VARCHAR(255),
  service_center_address VARCHAR(255),
  call_duration VARCHAR(255),
  marital_status VARCHAR(25),
  counseling_service_rating VARCHAR(255),
  how_did_you_hear VARCHAR(255),
  call_types VARCHAR(255),
  data_inputted_by VARCHAR(255),
  data_verified_by VARCHAR(255),
  data_verified_date VARCHAR(255),
  user_id INT NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

#### `users`
```sql
CREATE TABLE users (
  id INT PRIMARY KEY AUTO_INCREMENT,
  email VARCHAR(255) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  first_name VARCHAR(255),
  last_name VARCHAR(255),
  activated TINYINT DEFAULT 0,
  permissions TEXT,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

#### `districts`
```sql
CREATE TABLE districts (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL,
  division VARCHAR(255) NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

#### `thanas`
```sql
CREATE TABLE thanas (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL,
  district_id INT NOT NULL,
  district_name VARCHAR(255) NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

#### `camps`
```sql
CREATE TABLE camps (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL,
  district_id INT NOT NULL,
  district_name VARCHAR(255) NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

#### `referrals`
```sql
CREATE TABLE referrals (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL,
  address VARCHAR(255) NOT NULL,
  district_id INT NOT NULL,
  district_name VARCHAR(255) NOT NULL,
  thana_id INT NOT NULL,
  thana_name VARCHAR(255) NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

---

## Security

### Authentication
- JWT-based token authentication
- Token expiration: 60 minutes (configurable)
- Refresh token support: 7 days

### Password Security
- bcrypt hashing algorithm
- Minimum password length: 8 characters
- Passwords never stored in plain text

### API Security
- CORS enabled for specific origins
- Rate limiting (recommended for production)
- SQL injection protection via SQLAlchemy ORM
- XSS protection via content validation

### Best Practices
1. Use HTTPS in production
2. Set strong SECRET_KEY in environment variables
3. Regularly update dependencies
4. Implement rate limiting
5. Enable database backups
6. Use environment-specific configurations
7. Implement logging and monitoring

---

## Troubleshooting

### Common Issues

#### 1. Cannot connect to database
**Symptoms:** Database connection errors

**Solutions:**
- Check MariaDB is running: `docker-compose ps`
- Verify database credentials in `.env` file
- Check network connectivity
- Ensure database exists: `lv_db`

#### 2. JWT Token Invalid
**Symptoms:** 401 Unauthorized errors

**Solutions:**
- Token may be expired - login again
- Check SECRET_KEY in backend `.env`
- Clear browser localStorage
- Verify token format in Authorization header

#### 3. CORS Errors
**Symptoms:** Cross-origin errors in browser console

**Solutions:**
- Add frontend URL to `origins` list in `main.py`
- Check CORS middleware configuration
- Verify request headers

#### 4. Frontend Not Loading
**Symptoms:** Blank page or build errors

**Solutions:**
- Check Node.js version (requires 20.x or 22.x)
- Run `pnpm install` to install dependencies
- Check console for errors
- Verify API URL in environment variables

#### 5. Slow Performance
**Solutions:**
- Add database indexes on frequently queried columns
- Implement pagination on large datasets
- Enable caching for static resources
- Optimize database queries

### Debug Mode

**Backend:**
```bash
# Enable debug logging
uvicorn app.main:app --reload --log-level debug
```

**Frontend:**
```bash
# Run with source maps
pnpm dev
```

### Logs

**Backend Logs:**
- Check Docker container logs: `docker-compose logs server`
- Application logs in console output

**Database Logs:**
- MariaDB logs: `docker-compose logs mariadb`

**Frontend Logs:**
- Browser console (F12)
- Network tab for API requests

---

## Environment Variables

### Backend (.env)
```env
# Database
MYSQL_USER=lv_user
MYSQL_PASSWORD=secret
MYSQL_HOST=mariadb
MYSQL_PORT=3306
MYSQL_DB=lv_db

# JWT
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
VITE_API_SITE_TITLE=Alapon Helpline CRM
VITE_API_SITE_DESC=Mental Health Helpline Management
```

---

## Maintenance

### Regular Tasks

**Daily:**
- Monitor system performance
- Check error logs
- Verify data backups

**Weekly:**
- Review user activity
- Generate summary reports
- Check disk space

**Monthly:**
- Update dependencies
- Review security patches
- Database optimization
- User access audit

### Database Backup

```bash
# Backup database
docker exec -it <mariadb_container> mysqldump -u lv_user -p lv_db > backup_$(date +%Y%m%d).sql

# Restore database
docker exec -i <mariadb_container> mysql -u lv_user -p lv_db < backup_20250101.sql
```

---

## Support

For technical support:
- Check this documentation first
- Review logs for error messages
- Contact system administrator
- Email: support@alapon.org (example)

---

**Document Version:** 1.0  
**Last Updated:** November 2025  
**Author:** System Documentation Team

