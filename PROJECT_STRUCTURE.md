# Project Structure

```
new_viztron/
├── backend/                      # Django backend
│   ├── accounts/                # User management app
│   │   ├── models.py           # User, AuditLog models
│   │   ├── serializers.py      # User serializers
│   │   ├── views.py            # Authentication views
│   │   ├── permissions.py      # Custom permissions
│   │   └── urls.py             # Account URLs
│   ├── visits/                  # Visit management app
│   │   ├── models.py           # Visitor, Visit, VisitApproval
│   │   ├── serializers.py      # Visit serializers
│   │   ├── views.py            # Visit viewsets
│   │   ├── consumers.py        # WebSocket consumers
│   │   ├── routing.py          # WebSocket routing
│   │   └── urls.py             # Visit URLs
│   ├── devices/                 # Device management app
│   │   ├── models.py           # Device, DeviceHealthLog
│   │   ├── serializers.py      # Device serializers
│   │   ├── views.py            # Device viewsets
│   │   └── urls.py             # Device URLs
│   ├── deliveries/              # Delivery tracking app
│   │   ├── models.py           # Delivery model
│   │   ├── serializers.py      # Delivery serializers
│   │   ├── views.py            # Delivery viewsets
│   │   └── urls.py             # Delivery URLs
│   ├── reports/                 # Reporting app
│   │   ├── views.py            # Dashboard, stats views
│   │   └── urls.py             # Report URLs
│   ├── templates/               # Mail/SMS templates app
│   │   ├── models.py           # MailTemplate, SMSTemplate
│   │   ├── serializers.py      # Template serializers
│   │   ├── views.py            # Template viewsets
│   │   └── urls.py             # Template URLs
│   ├── notifications/            # Notifications app
│   │   └── tasks.py            # Celery tasks
│   ├── exports/                 # Export functionality
│   │   ├── views.py            # CSV/XLSX/PDF exports
│   │   └── urls.py             # Export URLs
│   ├── config/                  # Django settings
│   │   ├── settings.py         # Main settings
│   │   ├── urls.py             # Root URLs
│   │   ├── wsgi.py             # WSGI config
│   │   ├── asgi.py             # ASGI config
│   │   └── celery.py           # Celery config
│   ├── fixtures/                # Seed data
│   │   └── seed_data.json      # Sample data
│   ├── manage.py                # Django management
│   ├── requirements.txt        # Python dependencies
│   ├── Dockerfile              # Backend Dockerfile
│   └── pytest.ini              # Pytest configuration
│
├── frontend/                     # React PWA frontend
│   ├── src/
│   │   ├── pages/              # Page components
│   │   │   ├── kiosk/          # Kiosk pages
│   │   │   │   ├── KioskWelcome.jsx
│   │   │   │   ├── KioskNewVisitor.jsx
│   │   │   │   ├── KioskQRScanner.jsx
│   │   │   │   └── KioskPreRegister.jsx
│   │   │   ├── reception/     # Reception pages
│   │   │   │   └── ReceptionDashboard.jsx
│   │   │   ├── host/           # Host pages
│   │   │   │   └── HostPortal.jsx
│   │   │   ├── admin/          # Admin pages
│   │   │   │   ├── AdminDevices.jsx
│   │   │   │   ├── AdminTemplates.jsx
│   │   │   │   └── AdminUsers.jsx
│   │   │   └── auth/           # Auth pages
│   │   │       └── Login.jsx
│   │   ├── components/         # Reusable components
│   │   │   ├── Layout.jsx
│   │   │   ├── ProtectedRoute.jsx
│   │   │   ├── QRScanner.jsx
│   │   │   └── PhotoCapture.jsx
│   │   ├── contexts/          # React contexts
│   │   │   ├── ThemeContext.jsx
│   │   │   └── AuthContext.jsx
│   │   ├── services/          # API services
│   │   │   ├── api.js         # Axios instance
│   │   │   └── offlineQueue.js # Offline sync
│   │   ├── App.jsx            # Main app component
│   │   ├── main.jsx           # Entry point
│   │   └── index.css          # Global styles
│   ├── tests/                  # Tests
│   │   └── e2e/               # E2E tests
│   │       ├── kiosk.spec.js
│   │       ├── reception.spec.js
│   │       └── host.spec.js
│   ├── public/                # Static assets
│   ├── package.json           # Node dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── tailwind.config.js     # Tailwind config
│   ├── playwright.config.js   # Playwright config
│   └── Dockerfile.dev        # Frontend Dockerfile
│
├── nginx/                      # Nginx configuration
│   └── nginx.conf             # Production nginx config
│
├── docs/                       # Documentation
│   ├── openapi.yaml           # OpenAPI specification
│   ├── DEPLOYMENT.md          # Deployment guide
│   ├── API_EXAMPLES.md        # API usage examples
│   ├── ROADMAP.md             # Implementation roadmap
│   └── CHECKLIST.md           # QA checklist
│
├── .github/
│   └── workflows/
│       └── ci.yml             # CI/CD pipeline
│
├── docker-compose.yml          # Docker Compose config
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── README.md                  # Main README
├── SETUP_COMMANDS.md          # Setup commands
├── PROJECT_STRUCTURE.md       # This file
└── setup.sh                   # Setup script
```

## Key Files

### Backend
- **models.py**: Database models for each app
- **serializers.py**: DRF serializers for API
- **views.py**: API viewsets and views
- **urls.py**: URL routing
- **consumers.py**: WebSocket consumers (Channels)

### Frontend
- **App.jsx**: Main React app with routing
- **pages/**: Page components organized by feature
- **components/**: Reusable UI components
- **services/**: API client and offline queue
- **contexts/**: React context providers

### Configuration
- **docker-compose.yml**: Multi-container setup
- **.env.example**: Environment variables template
- **requirements.txt**: Python dependencies
- **package.json**: Node.js dependencies

## Database Schema

### Core Tables
- `users`: User accounts with roles
- `visitors`: Visitor profiles
- `visits`: Visit records
- `visit_approvals`: Approval history
- `devices`: Registered kiosk devices
- `device_health_logs`: Device health metrics
- `deliveries`: Delivery/vendor records
- `mail_templates`: Email templates
- `sms_templates`: SMS templates
- `audit_logs`: System audit trail

## API Endpoints

### Authentication
- `POST /api/auth/users/login/` - Login
- `POST /api/auth/users/logout/` - Logout
- `GET /api/auth/users/me/` - Current user

### Visits
- `GET /api/visits/` - List visits
- `POST /api/visits/` - Create visit
- `POST /api/visits/pre-register/` - Pre-register
- `POST /api/visits/{id}/checkin/` - Check in
- `POST /api/visits/{id}/checkout/` - Check out
- `POST /api/visits/{id}/approve/` - Approve
- `POST /api/visits/{id}/reject/` - Reject
- `POST /api/visits/{id}/verify-token/` - Verify QR

### Devices
- `GET /api/devices/` - List devices
- `POST /api/devices/` - Register device
- `POST /api/devices/{id}/heartbeat/` - Update heartbeat

### Reports & Exports
- `GET /api/reports/dashboard/` - Dashboard stats
- `GET /api/exports/visits/csv/` - Export CSV
- `GET /api/exports/visits/xlsx/` - Export XLSX
- `GET /api/exports/visits/pdf/` - Export PDF

