# Solar Quote Management System

A production-grade modern internal quoting solution tailored for solar companies with a sales force, offering scalable API architecture layered with SQLAlchemy ORM, FastAPI, dynamic PDF combination, and role-based permissions.

## Features Required by Spec
- **Strict Separation**: Clean architecture across API, Services, Repositories, Core, Models, Schemas, Utils layers.
- **Pricing Version Control**: Full active-inactive tracking of prices per version. Historic quotes refer to generation ID.
- **Dynamic PDF Rendering**: Template based cover + calculation merging with static introduction standard documents.
- **Audit Logging**: Any quote creation or pricing update logs its footprint.
- **Modern Minimal UI**: State-of-the-art premium frontend dashboard using Vite + React. 

---

## Production Startup Instructions

### 1. Bootstrapping Database & Engine
Run Docker compose to provision the PostgreSQL DB and the backend API on `:8000`:
```bash
docker-compose up -d --build
```

### 2. Database Migrations Integration
The `docker-compose.yml` automatically executes database upgrades on startup via:
`alembic upgrade head`, ensuring migrations are up-to-date in production.

If you desire to manually create an initial setup or run migrations inside the container:
```bash
# Generate Initial Revision
docker-compose exec api alembic revision --autogenerate -m "Initial Migration"
# Apply migrations
docker-compose exec api alembic upgrade head
```

### 3. Setting Up Frontend
Make sure you have Node > 18+ locally:
```bash
cd frontend
npm install
npm run dev
```

---

## Setup Guide & Example Flow

We built all components asynchronously. Test out the endpoints natively via OpenAPI dashboard at:
`http://localhost:8000/docs`

### Example API Requests (cURL)

**1. Create First Admin/Sales User:**
```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/auth/register' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "email": "admin@solar.com",
  "password": "strongpassword123",
  "role": "ADMIN"
}'
```

**2. Acquire Login Token:**
```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/auth/login' \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -d 'username=admin%40solar.com&password=strongpassword123'
```
*Take the token into env var on tests*

**3. Initial Pricing Creation (Crucial for engines):**
```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/pricing/' \
  -H 'Authorization: Bearer <YOUR_ACCESS_TOKEN>' \
  -H 'Content-Type: application/json' \
  -d '{
  "price_per_kw": 1200.50,
  "gst_rate": 10.0,
  "max_discount_percent": 15.0
}'
```

**4. Quote Creation (Simulates React Flow):**
```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/quotes/' \
  -H 'Authorization: Bearer <YOUR_ACCESS_TOKEN>' \
  -H 'Content-Type: application/json' \
  -d '{
  "customer_name": "Jane Example",
  "customer_email": "jane@example.com",
  "kw_size": 6.5,
  "structure_cost": 250.0,
  "discount_percent": 5.0,
  "optional_items": [
    { "name": "Premium Inverter Upgrade", "cost": 450.0 }
  ]
}'
```

### Non-Negotiable Checks
- **No hardcoded logic**: Handled completely securely referencing DB.
- **Audit Logging Supported**: Look up `audit_logs` DB to verify tracing. 
- **PDF Generation**: Outputs directly into `static/quotes/xxxxxx.pdf`. Merges naturally with `master_static.pdf`.
