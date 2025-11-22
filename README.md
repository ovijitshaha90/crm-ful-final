# Alapon Helpline CRM System

> A comprehensive Customer Relationship Management system for mental health helplines, designed for both National and Rohingya Alapon helpline services.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11-green)
![Vue](https://img.shields.io/badge/vue-3.5-brightgreen)
![FastAPI](https://img.shields.io/badge/fastapi-latest-teal)
![License](https://img.shields.io/badge/license-MIT-yellow)

---

## 🌟 Overview

The Alapon Helpline CRM is a specialized system designed to manage mental health helpline operations. It helps counselors track calls, manage caller information, coordinate referrals, generate reports, and ultimately provide better service to those in need.

### Key Features

- 📞 **Call Management** - Track detailed caller information and counseling sessions
- 📊 **Reporting & Analytics** - Generate comprehensive reports with filtering options
- 🗺️ **Geographic Management** - Manage districts, thanas, and refugee camps
- 🏥 **Referral System** - Maintain database of service centers and track referrals
- 📚 **Knowledge Base** - Resources and training materials for counselors
- 👥 **User Management** - Role-based access control with groups and permissions
- 📈 **Data Export** - CSV export for analysis and reporting
- 🔒 **Security** - JWT authentication, encrypted passwords, secure data handling

---

## 📋 Documentation

This project includes comprehensive documentation:

| Document | Description |
|----------|-------------|
| **[DOCUMENTATION.md](./DOCUMENTATION.md)** | Complete technical documentation, API reference, database schema |
| **[CALL_CENTER_WORKFLOW.md](./CALL_CENTER_WORKFLOW.md)** | Call center operations, SOPs, quality assurance guidelines |
| **[CRM_STRATEGY_GUIDE.md](./CRM_STRATEGY_GUIDE.md)** | CRM strategy and implementation guide for beginners |
| **[DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)** | Step-by-step deployment instructions for production |

---

## 🚀 Quick Start

### Prerequisites

**Option 1: Using Docker (Recommended)**
- Docker 24.x or higher
- Docker Compose v2.x or higher

**Option 2: Traditional Installation**
- Python 3.11+
- Node.js 20.x or 22.x
- MariaDB 11.1
- Nginx

### Installation

#### With Docker

```bash
# 1. Clone the repository
git clone <repository-url>
cd py-crm

# 2. Create environment file
cd backend
cp .env.example .env
# Edit .env with your configuration

# 3. Build and start services
cd ..
docker-compose up -d --build

# 4. Build frontend
cd front
pnpm install
pnpm build

# 5. Access the application
# Frontend: http://localhost:8080
# Backend API: http://localhost:8000/docs
# phpMyAdmin: http://localhost:8082
```

#### Without Docker

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for detailed installation instructions.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Vue.js Frontend                           │
│                 (Port 5173 dev / 8080 prod)                      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ HTTP/HTTPS (REST API)
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                      FastAPI Backend                             │
│                       (Port 8000)                                │
│                                                                  │
│  • Authentication (JWT)                                          │
│  • Business Logic                                                │
│  • Data Validation                                               │
│  • API Endpoints                                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ SQLAlchemy ORM
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                     MariaDB Database                             │
│                       (Port 3306)                                │
│                                                                  │
│  • Caller Information                                            │
│  • Users & Permissions                                           │
│  • Geographic Data                                               │
│  • Referral Centers                                              │
│  • Resources/Posts                                               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
py-crm/
├── backend/                    # Python FastAPI backend
│   ├── app/
│   │   ├── main.py            # Application entry point
│   │   ├── database.py        # Database configuration
│   │   ├── models.py          # SQLAlchemy models
│   │   ├── schemas.py         # Pydantic schemas
│   │   ├── auth_utils.py      # JWT authentication
│   │   ├── middleware.py      # Custom middleware
│   │   ├── routes/            # API route handlers
│   │   │   ├── auth_routes.py
│   │   │   ├── callerinfos_routes.py
│   │   │   ├── districts_routes.py
│   │   │   ├── thanas_routes.py
│   │   │   ├── camps_routes.py
│   │   │   ├── referrals_routes.py
│   │   │   ├── users_routes.py
│   │   │   ├── groups_routes.py
│   │   │   └── post_routes.py
│   │   └── controllers/       # Business logic
│   └── requirements.txt       # Python dependencies
│
├── front/                     # Vue.js frontend
│   ├── src/
│   │   ├── main.js           # App entry point
│   │   ├── App.vue           # Root component
│   │   ├── router/           # Vue Router
│   │   ├── stores/           # Pinia state management
│   │   ├── components/       # Reusable components
│   │   ├── layouts/          # Layout components
│   │   ├── views/            # Page components
│   │   └── services/         # API services
│   ├── package.json          # Node dependencies
│   └── vite.config.js        # Vite configuration
│
├── db/                        # Database files
│   ├── gbcrm.sql             # Database schema
│   └── lv_db/                # MariaDB data directory
│
├── nginx/                     # Nginx configuration
│   └── nginx.conf
│
├── dockerfiles/               # Docker configurations
│   ├── python.dockerfile
│   └── pnpm.dockerfile
│
├── docker-compose.yml         # Docker Compose configuration
│
└── Documentation/             # Comprehensive docs
    ├── DOCUMENTATION.md
    ├── CALL_CENTER_WORKFLOW.md
    ├── CRM_STRATEGY_GUIDE.md
    └── DEPLOYMENT_GUIDE.md
```

---

## 🔑 Key Technologies

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Python SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **PyMySQL** - Pure Python MySQL driver
- **Passlib** - Password hashing library
- **Python-JOSE** - JWT token implementation
- **Uvicorn** - Lightning-fast ASGI server

### Frontend
- **Vue 3** - Progressive JavaScript framework
- **Vue Router** - Official router for Vue.js
- **Pinia** - Vue store (state management)
- **Axios** - Promise-based HTTP client
- **TailwindCSS** - Utility-first CSS framework
- **DaisyUI** - Tailwind CSS component library
- **Vite** - Next generation frontend tooling
- **Lucide Vue** - Beautiful & consistent icon toolkit

### Database
- **MariaDB 11.1** - Open-source relational database

### DevOps
- **Docker** - Containerization platform
- **Docker Compose** - Multi-container Docker applications
- **Nginx** - High-performance web server

---

## 📖 Usage Guide

### For Administrators

**Initial Setup:**
1. Create user accounts for counselors
2. Set up user groups and permissions
3. Add geographic data (districts, thanas, camps)
4. Add referral centers
5. Create resource categories and posts

**Ongoing Management:**
- Monitor system usage via dashboard
- Review data quality
- Generate monthly reports
- Manage user access
- Backup database regularly

### For Counselors

**Daily Workflow:**
1. Login to system
2. Answer incoming calls
3. Provide counseling and support
4. Enter caller information into CRM (within 5 minutes)
5. Make referrals if needed
6. Schedule follow-ups for high-risk cases
7. Complete data entry for all calls

**See [CALL_CENTER_WORKFLOW.md](./CALL_CENTER_WORKFLOW.md) for detailed procedures**

### For Supervisors

**Responsibilities:**
- Review caller records for quality
- Monitor counselor performance
- Generate weekly/monthly reports
- Verify high-risk case handling
- Provide feedback and training
- Ensure data quality standards

---

## 🔐 Security Features

- **JWT Authentication** - Secure token-based authentication
- **Password Hashing** - bcrypt algorithm for password security
- **Role-Based Access Control** - Granular permissions system
- **CORS Protection** - Controlled cross-origin requests
- **SQL Injection Prevention** - ORM-based queries
- **XSS Protection** - Input validation and sanitization
- **HTTPS Ready** - SSL/TLS certificate support
- **Audit Trails** - Track data creation and modifications

---

## 📊 Sample Reports

The system can generate:

1. **Caller List Report** - Detailed list of all calls with filters
2. **Summary Report** - Statistical breakdown by age, gender, location
3. **Location Report** - Geographic distribution of calls
4. **Monthly Analytics** - Trends and patterns over time
5. **Referral Report** - Tracking of referral outcomes
6. **Performance Report** - Counselor and team metrics

All reports are exportable to CSV for further analysis.

---

## 🌍 Supported Locales

**Primary Language:** English

**Caller Nationalities Supported:**
- National (Bangladeshi citizens)
- Rohingya (Refugee population)

**Geographic Coverage:**
- All districts of Bangladesh
- Thanas (sub-districts)
- Rohingya refugee camps in Cox's Bazar

---

## 🔄 Data Flow Example

### Creating a Caller Record

```
1. Counselor receives call
   ↓
2. Counselor provides support and counseling
   ↓
3. After call ends, counselor logs into CRM
   ↓
4. Clicks "Add Caller Information"
   ↓
5. Fills out form:
   - Basic info (name, age, sex)
   - Location (district/thana/camp)
   - Problem description
   - Symptoms
   - Risk assessment
   - Actions taken
   - Referral (if made)
   ↓
6. System validates data
   ↓
7. System auto-calculates:
   - Age category
   - Data inputted by (counselor name)
   - Timestamp
   ↓
8. Record saved to database
   ↓
9. Available in reports immediately
   ↓
10. Supervisor can review for quality
```

---

## 🧪 Testing

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd front
pnpm test
```

### Manual Testing Checklist

```
☐ Login with valid credentials
☐ Create a caller record
☐ Edit a caller record
☐ Delete a caller record
☐ Search for caller records
☐ Generate a report
☐ Export to CSV
☐ Add a district
☐ Add a thana
☐ Add a camp
☐ Add a referral center
☐ Create a resource post
☐ Create a new user
☐ Assign user to group
☐ Logout
```

---

## 🐛 Troubleshooting

### Common Issues

**Can't login:**
- Check username/password
- Verify user is activated
- Check backend logs
- Ensure JWT secret is configured

**Data not saving:**
- Check required fields are filled
- Review validation errors
- Check database connection
- Review backend logs

**Reports not generating:**
- Check date filters
- Verify data exists for the period
- Check CSV download permissions
- Review browser console for errors

**See [DOCUMENTATION.md](./DOCUMENTATION.md) for detailed troubleshooting**

---

## 📞 Support

For technical support:

1. Check relevant documentation
2. Review logs for error messages
3. Search existing issues
4. Contact system administrator

**Documentation:**
- Technical: DOCUMENTATION.md
- Operations: CALL_CENTER_WORKFLOW.md
- Strategy: CRM_STRATEGY_GUIDE.md
- Deployment: DEPLOYMENT_GUIDE.md

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- Built for mental health helpline services
- Designed to serve both national and refugee communities
- Inspired by the need for better data management in humanitarian work
- Special thanks to all counselors and staff working on the frontlines

---

## 📈 Roadmap

### Version 1.1 (Planned)
- [ ] Multi-language support (Bengali)
- [ ] SMS notifications
- [ ] Advanced analytics dashboard
- [ ] Call recording integration
- [ ] Mobile app for counselors
- [ ] WhatsApp integration

### Version 2.0 (Future)
- [ ] AI-powered risk assessment
- [ ] Predictive analytics
- [ ] Automated follow-up reminders
- [ ] Integration with national health systems
- [ ] Voice-to-text transcription

---

## 📞 Contact Information

**Project Maintainer:** Alapon Helpline Team  
**Website:** [Coming Soon]  
**Support Email:** support@alapon.org (example)

---

## 🌟 Star This Repository

If you find this project helpful, please consider giving it a star ⭐

Your support helps us continue improving mental health services!

---

**Last Updated:** November 2025  
**Version:** 1.0.0  
**Status:** Production Ready ✅

