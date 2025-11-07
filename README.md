# IBPS Integrated Backend (Scraper + Django REST API)

A ready-to-run project that includes:
- IBPS web scraper (management command): `python manage.py scrape_ibps`
- Token-based login endpoint: `POST /api/login/`
- Protected jobs endpoint: `GET /api/jobs/` (reads from `data/ibps_jobs.csv`)

## Quickstart

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
# A test user will be auto-created after migrations:
#   username: testuser
#   password: testpass123

# Run the scraper to generate CSV
python manage.py scrape_ibps

# Start the server
python manage.py runserver
```

### Endpoints

**Login (Token)**
```
POST /api/login/
Content-Type: application/json
{
  "username": "testuser",
  "password": "testpass123"
}
```
Response:
```
{"token":"<token string>"}
```

**Jobs (requires Token in Authorization header)**
```
GET /api/jobs/
Authorization: Token <token string>
```
Response:
```json
[
  {
    "Job Title": "...",
    "Location": "India",
    "Post/Publish Date": "Not Specified",
    "Detail Link": "https://www.ibps.in/..."
  }
]
```

## Notes
- The scraper targets public content on https://www.ibps.in. Selectors are resilient but may need tweaks if the site changes.
- CSV is stored at `data/ibps_jobs.csv` and read by `/api/jobs/` endpoint.
- For production, consider persisting jobs to a database model and adding pagination/filters.
```
