# Smart Urban Parking Assistance System (SUPAS)

A web-based parking management platform designed to help drivers find parking spaces while enabling parking operators and administrators to manage parking facilities.

## Project Overview

The **Smart Urban Parking Assistance System (SUPAS)** provides a centralized platform for managing parking zones, parking spaces, vehicles, and parking sessions.

The system has three main user roles:

- **Drivers:** Find available parking, manage vehicles, and view parking sessions and history.
- **Parking Operators:** Monitor and manage assigned parking facilities.
- **Administrators:** Manage the parking network, users, parking zones, spaces, and system analytics.

## Screenshots

The following screenshots show the application's user interface.

### Public Home Page

![SUPAS Home Page](screenshots/home.png)

### Administrator Dashboard

![Administrator Dashboard](screenshots/admin-dashboard.png)

### Parking Network Management

![Parking Network Management](screenshots/manage-parking-network.png)

### Driver Dashboard

![Driver Dashboard](screenshots/driver-dashboard.png)

### Driver Account Services

![Driver Account Services](screenshots/account-services.png)

### Find Parking

![Find Parking Interface](screenshots/find-parking.png)

## Main Features

### Driver Features
- User registration and authentication.
- Vehicle management.
- Search for nearby parking facilities.
- View parking zones and available spaces.
- Select parking spaces and vehicles.
- View parking sessions and parking history.
- Access notifications and profile information.

### Operator Features
- Operator dashboard.
- Monitor assigned parking spaces.
- Manage parking-space availability and status.
- View parking activity.

### Administrator Features
- Administrator dashboard and system statistics.
- Manage parking zones and spaces.
- Manage the parking network.
- View system analytics and reports.
- Monitor users, parking sessions, and revenue information.

### Backend Features
- REST API built with Django REST Framework.
- Authentication and role-based access control.
- Parking-zone and parking-space management.
- Parking-session management.
- Notification management.
- Nearby parking discovery.
- Reservation-expiry management command.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React 19 |
| Build Tool | Vite |
| Routing | React Router |
| Styling | Tailwind CSS |
| HTTP Client | Axios |
| Backend | Python, Django 5.2 |
| API | Django REST Framework |
| Authentication | SimpleJWT |
| Database | SQLite for local development; PostgreSQL for production |
| Web Server | Gunicorn |
| Static Files | WhiteNoise |

## System Architecture

```text
        DRIVER / OPERATOR / ADMIN
                   |
                   v
          REACT FRONTEND
          (Vite Application)
                   |
              HTTP / REST
                   |
                   v
          DJANGO REST API
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
    Accounts    Parking    Notifications
       |           |           |
       +-----------+-----------+
                   |
                   v
                Reports
                   |
                   v
              DATABASE
          SQLite / PostgreSQL
```

## Backend API

The backend exposes REST API endpoints for the application's main services.

| Endpoint | Purpose |
|---|---|
| `/api/auth/` | Authentication and account services |
| `/api/vehicles/` | Vehicle management |
| `/api/parking-zones/` | Parking-zone management |
| `/api/parking-slots/` | Parking-space management |
| `/api/parking-sessions/` | Parking-session management |
| `/api/parking/nearby/` | Nearby parking discovery |
| `/api/notifications/` | Notifications |
| `/api/reports/analytics/` | System analytics |

### Backend Communication Evidence

During frontend testing on 29 November 2026, the Django development server returned successful HTTP `200` responses for requests to:

- `/api/parking-slots/`
- `/api/parking-sessions/`
- `/api/notifications/`
- `/api/notifications/unread-count/`

The parking-slot endpoint returned data, while the parking-session endpoint returned an empty response collection at the time of testing.

This confirms successful communication between the frontend and these backend API endpoints during the test.

## Project Structure

```text
smart-urban-parking-assistance-system/
│
├── backend/
│   ├── accounts/
│   ├── parking/
│   ├── vehicles/
│   ├── notifications/
│   ├── reports/
│   ├── config/
│   ├── requirements.txt
│   └── manage.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── routes/
│   │   ├── services/
│   │   └── utils/
│   ├── package.json
│   └── vite.config.js
│
├── screenshots/
│   ├── home.png
│   ├── admin-dashboard.png
│   ├── manage-parking-network.png
│   ├── driver-dashboard.png
│   ├── account-services.png
│   └── find-parking.png
│
└── README.md
```

## Installation and Local Setup

### Prerequisites

Install the following:

- Python 3.11 or later
- Node.js and npm
- Git
- PostgreSQL (if using PostgreSQL locally)

### 1. Clone the Repository

```bash
git clone https://github.com/nsgilbert23/smart-urban-parking-assistance-system.git
cd smart-urban-parking-assistance-system
```

### 2. Set Up the Backend

Open a terminal in the project root:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create your environment file:

```powershell
Copy-Item .env.example .env
```

For local development, review the environment variables and use the development SQLite configuration supplied in `.env.example`.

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

The backend will be available at:

`http://127.0.0.1:8000/`

### 3. Set Up the Frontend

Open another terminal:

```powershell
cd frontend
npm install
```

Create the frontend environment file:

```powershell
Copy-Item .env.example .env
```

The default API configuration is:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Start the frontend:

```powershell
npm run dev
```

Vite will display the local frontend address in the terminal.

## Testing

### Backend

From the backend directory:

```powershell
python manage.py test
```

### Frontend

From the frontend directory:

```powershell
npm run lint
npm run build
```

## My Contributions

**Gilbert Nsengimana — Backend API Developer & Frontend Contributor**

My contributions to the collaborative project include:

- Developing and modifying backend functionality using Django and Django REST Framework.
- Contributing to parking-session and parking-history functionality.
- Working on notification APIs and frontend integration.
- Contributing to operator dashboard functionality.
- Contributing to administrator dashboard and analytics functionality.
- Working on nearby parking discovery.
- Contributing to frontend pages, routing, and API integration.
- Participating in backend testing and deployment preparation.

## Future Improvements

- Integrate and validate real parking sensor hardware.
- Improve real-time parking availability updates.
- Complete and validate payment-provider integrations.
- Improve automated testing and deployment.
- Enhance the user experience on mobile devices.

## Project Status

The project has a React frontend and Django REST API. Local backend communication has been tested successfully for parking slots, parking sessions, and notifications.

Some integrations and production deployment requirements still need further validation.

---

**Repository:** [Smart Urban Parking Assistance System](https://github.com/nsgilbert23/smart-urban-parking-assistance-system)

