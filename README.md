# Prism Viewer – Web App with Plugin Support

Overview
Prism Viewer is a modular web application for calculating and visualizing 3D shapes. It has a React frontend, a Django REST API backend, and a simple plugin interface so new shapes can be added (example: Cylinder).

Monorepo Layout
- `frontend/` – React + React-Three-Fiber UI
- `backend/` – Django REST Framework API
- `plugins/shape-cylinder/` – local example plugin (optional)

Key Features
- Prism CRUD via REST
- Volume and surface-area calculations
- Simple CAD data endpoint (box/cylinder metadata)
- 3D viewer using Three.js (through React-Three-Fiber)

Getting Started

1) Backend (API)
Prerequisites: Python 3.10+, pip
```
cd backend
python -m venv .venv
# Windows
source .venv/Scripts/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```
The backend API will be available at `http://localhost:8000`. The `django-cors-headers` package is included to allow requests from the frontend development server.

Optional: enable the Cylinder plugin in the same venv
```
pip install -e ../plugins/shape-cylinder
```

2) Frontend (Web)
Prerequisites: Node.js 18+
```
cd frontend
npm install
npm start
```
Notes
- Dev server runs on `http://localhost:3000` and proxies `/api` → `http://localhost:8000`.
- To point at a different backend, set `REACT_APP_API_BASE` before `npm start`.

API Endpoints
- GET `/api/prisms/` – list prisms
- POST `/api/prisms/` – create
- GET `/api/prisms/<id>/` – retrieve
- PUT/PATCH `/api/prisms/<id>/` – update
- DELETE `/api/prisms/<id>/` – delete
- GET `/api/prisms/<id>/compute/` – compute by saved record
- GET `/api/prisms/<id>/cad/` – CAD metadata by saved record
- GET `/api/prisms/compute/?shape=rectangular&length=2&width=1&height=1` – on‑the‑fly compute
- GET `/api/prisms/plugins/` – List available plugins and their parameters.
- POST `/api/prisms/plugins/install/` – Install a new plugin from a pip source (e.g., local path or Git URL).

Plugin System
The application features a dynamic plugin system that allows new shapes to be installed at runtime via a REST API endpoint. The frontend includes a UI to manage these installations.

- **Plugin Interface**: Plugins must implement the `ShapePlugin` protocol defined in `backend/prisms/plugin_interface.py`.
- **Cylinder Example**: The `cylinder` shape is included as a built-in default. It can also be installed dynamically from the `plugins/shape-cylinder` directory using the frontend's installer. This demonstrates how external plugins are loaded.

UI Flow
1) Select shape → 2) Enter parameters → 3) See volume/surface area → 4) Interact with the 3D model. If a plugin is not listed, it can be added via the "Install plugin" interface.

Running with Docker
Prerequisites: Docker and Docker Compose
The entire application stack (Frontend + Backend + PostgreSQL DB) can be launched with a single command from the root of the project:
```
docker-compose up --build
```
This command will:
1. Build the Docker images for the frontend and backend services.
2. Start containers for the database, backend, and frontend.
3. Apply database migrations automatically.

The web application will be available at `http://localhost:3000`. The backend API is proxied through the frontend's Nginx server, so all requests are handled on that single port.
To stop the application, press `Ctrl+C` in the terminal where `docker-compose` is running.

Testing
The project is equipped with unit tests for both the backend and frontend, and a CI/CD pipeline to automate the testing process.

Running Tests Locally
- **Backend**: Navigate to the `backend` directory and run `pytest`.
  ```
  cd backend
  pytest
  ```

- **Frontend**: Navigate to the `frontend` directory and run `npm test`.
  ```
  cd frontend
  npm test
  ```

CI/CD Pipeline
The CI/CD pipeline is defined in `.github/workflows/ci.yml` and is managed by GitHub Actions. It automatically runs all tests on every push to the `main` branch. If the tests pass, it will also build and push the production Docker images to Docker Hub.


