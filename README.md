# Smart Urban Parking Assistance System (SUPAS)

A web-based parking management platform designed to help drivers discover nearby parking facilities, manage reservations and vehicles, while enabling parking operators and administrators to manage parking operations.

## Project Overview

The **Smart Urban Parking Assistance System (SUPAS)** aims to improve urban parking management through a centralized digital platform.

Drivers can discover available parking locations, manage their vehicles and reservations, and monitor parking sessions. Parking operators can manage parking facilities and monitor parking activity, while administrators can oversee the platform and access operational analytics.

The system is designed around three main user roles:

- **Drivers:** Discover parking, manage vehicles and reservations, and view parking history.
- **Parking Operators:** Manage assigned parking facilities, parking slots and parking sessions.
- **Administrators:** Manage the platform, monitor parking operations and access reports.

## Key Features

### Driver Features
- User registration and authentication.
- JWT-based authentication.
- Google sign-in integration.
- Vehicle registration and management.
- Nearby parking discovery.
- Parking zone and slot availability information.
- Parking reservations with expiration.
- Parking session tracking and history.
- In-app notifications.
- Profile management and password recovery.

### Operator Features
- Operator dashboard.
- View assigned parking facilities.
- Monitor parking slots and their statuses.
- Manage parking operations.
- Support vehicle check-in and checkout workflows.

### Administrator Features
- Administrative dashboard.
- Manage parking zones and coordinates.
- Create and manage parking slots.
- Manage parking pricing rules.
- Monitor users, parking sessions and revenue.
- View parking analytics and reports.

### Smart Parking and Payment Features
- Parking sensor event endpoint.
- Parking slot status management.
- Reservation expiration management.
- Parking cost calculation using pricing rules.
- Cash payment recording.
- Optional MTN MoMo and Airtel Money integrations.

> Mobile-money integrations require merchant credentials and provider configuration. Their presence in the application does not imply that live transactions are enabled.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React 19 |
| Build Tool | Vite |
| Styling | Tailwind CSS 4 |
| Routing | React Router |
| HTTP Client | Axios |
| Backend | Python, Django 5.2 |
| REST API | Django REST Framework |
| Authentication | JWT, SimpleJWT |
| Database | PostgreSQL (production), SQLite (local development) |
| Production Server | Gunicorn |
| Static Files | WhiteNoise |
| Version Control | Git and GitHub |
| Deployment Configuration | Render Blueprint |

## System Architecture

SUPAS follows a client-server architecture.

The React frontend communicates with the Django REST API through HTTP requests. The backend handles authentication, business logic, permissions, database operations and API responses.

```text
             DRIVER / OPERATOR / ADMIN
                       |
                       v
              REACT FRONTEND
             (Vite + Tailwind CSS)
                       |
                  HTTP / REST
                       |
                       v
                DJANGO REST API
                       |
          +------------+-------------+
          |            |             |
          v            v             v
      Accounts      Parking       Notifications
          |            |             |
          +------------+-------------+
                       |
                       v
                  PostgreSQL
```

### Main Backend Applications

- `accounts` — User accounts, authentication, profiles and password recovery.
- `vehicles` — Vehicle registration and management.
- `parking` — Parking zones, slots, pricing, reservations and sessions.
- `notifications` — In-app notifications.
- `reports` — Administrative analytics and reports.

## API Overview

The backend exposes REST API endpoints under `/api/`.

| API endpoint | Purpose |
|---|---|
| `/api/auth/` | Registration, login, logout and authentication |
| `/api/auth/me/` | Current authenticated user |
| `/api/vehicles/` | Vehicle management |
| `/api/parking-zones/` | Parking zone management |
| `/api/parking-slots/` | Parking slot management |
| `/api/pricing-rules/` | Parking pricing rules |
| `/api/parking-sessions/` | Parking session management |
| `/api/parking/nearby/` | Nearby parking discovery |
| `/api/parking/locations/` | Public parking location information |
| `/api/operator/dashboard/` | Operator dashboard data |
| `/api/admin/dashboard/` | Administrator dashboard data |
| `/api/notifications/` | User notifications |
| `/api/reports/analytics/` | Parking analytics |
| `/api/sensor-events/` | Parking sensor events |

The API applies authentication and role-based permissions to protected operations.

## Project Structure

```text
smart-urban-parking-assistance-system/
│
├── backend/
│   ├── accounts/
│   ├── vehicles/
│   ├── parking/
│   ├── notifications/
│   ├── reports/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/
│   │   └── ...
│   ├── package.json
│   └── vite.config.js
│
├── render.yaml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Node.js and npm
- Git
- A code editor such as Visual Studio Code

### 1. Clone the repository

```bash
git clone https://github.com/nsgilbert23/smart-urban-parking-assistance-system.git

cd smart-urban-parking-assistance-system
```

### 2. Set up the backend

Open a terminal:

```powershell
cd backend

python -m venv venv

.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Create a `.env` file by copying `.env.example`:

```powershell
Copy-Item .env.example .env
```

For local development, configure the environment with:

```env
DB_ENGINE=sqlite
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=your-local-development-secret
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,testserver
```

Apply database migrations:

```powershell
python manage.py migrate
```

Create an administrator account:

```powershell
python manage.py createsuperuser
```

Start the backend:

```powershell
python manage.py runserver
```

Backend address:

`http://127.0.0.1:8000/`

API base URL:

`http://127.0.0.1:8000/api/`

### 3. Set up the frontend

Open another terminal from the project root:

```powershell
cd frontend

npm ci
```

Create the frontend environment file:

```powershell
Copy-Item .env.example .env
```

Configure the API address:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Start the frontend:

```powershell
npm run dev
```

Frontend address:

`http://localhost:5173/`

## Testing and Quality Checks

### Frontend

```bash
cd frontend

npm run lint
npm run build
```

### Backend

```bash
cd backend

python manage.py test
python manage.py makemigrations --check --dry-run
python manage.py check --deploy
```

## Deployment

The repository contains a `render.yaml` configuration for deploying:

- React frontend as a static site.
- Django backend as a web service.
- PostgreSQL as the production database.
- A scheduled task for expiring parking reservations.

The current Render Blueprint uses paid backend, database and scheduled-job resources. Review the current provider pricing before provisioning them.

Production deployment requires secure environment configuration, HTTPS, PostgreSQL, SMTP configuration and the appropriate frontend/API origins.

See the environment examples in:

- `backend/.env.example`
- `frontend/.env.example`

Never commit production secrets, database passwords or payment provider credentials.

## My Contributions

**Gilbert Nsengimana — Backend and Frontend Developer**

My contributions to the Smart Urban Parking Assistance System include:

- Developed and modified backend functionality using Django and Django REST Framework.
- Contributed to parking history and parking session functionality.
- Worked on notification APIs and frontend notification interfaces.
- Contributed to operator dashboard functionality.
- Developed and improved administrative dashboard and analytics functionality.
- Contributed to nearby parking discovery and related API functionality.
- Worked on frontend pages, routing and API integration.
- Contributed to backend testing and deployment preparation.

These contributions were completed as part of the project's development process.

## Future Improvements

- Deploy a stable public demonstration using affordable hosting.
- Expand integration with smart parking sensors and IoT devices.
- Improve real-time parking availability updates.
- Complete and verify live mobile-money payment integrations.
- Improve monitoring, logging and automated testing.

## License

This project is available under the MIT License, as specified in the repository's license file.
