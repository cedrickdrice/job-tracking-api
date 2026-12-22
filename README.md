# Job Tracking API

A Django REST API for managing a personal job search. Users can organize companies, job boards and job listings, track applications and their status, keep interview notes, and store application CVs and interview recordings.

The API uses Django REST Framework, PostgreSQL and JWT authentication. Records are scoped to their owner; authenticated users can only access their own job-search data.

## Features

- CRUD operations for companies, job sites, jobs, applications and interviews.
- Track application dates, status and notes, with filters by status, date range and company.
- Upload and download a CV for an application.
- Record interview schedules, questions and notes, and upload or download interview recordings.
- Dashboard totals and application counts by status and week.
- OpenAPI schema with Swagger UI and ReDoc.

## API reference

The API is rooted at `/api`. Each entity has an endpoint table and a separate fields table. Data endpoints require a JWT access token unless stated otherwise. Token endpoints are public. Resource access is scoped to the authenticated user. Detail routes use a `public_id` UUID. Updates use `PATCH`; `PUT` is not enabled. Resource records include read-only `public_id` (UUID), `created_at` (date-time), and `updated_at` (date-time) fields.

### Authentication and user

| Method type | Endpoint | Description |
|---|---|---|
| `POST` | `/api/auth/token/` | Authenticate a user and issue JWTs. Public endpoint; access tokens last 60 minutes and refresh tokens last 7 days. |
| `POST` | `/api/auth/token/refresh/` | Use a refresh token to issue a new access token. Public endpoint. |
| `GET` | `/api/auth/me/` | Retrieve the authenticated user's profile. Requires JWT. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `username` | String | Required for token creation; read-only in the profile. |
| `password` | String | Required for token creation. |
| `refresh` | String | Required for token refresh. |
| `email` | Email | Read-only profile field. |
| `first_name` | String | Read-only profile field. |
| `last_name` | String | Read-only profile field. |
| `public_id` | UUID | Read-only profile identifier. |
| `created_at`, `updated_at` | Date-time | Read-only profile timestamps. |

### Companies

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/companies/` | List companies owned by the authenticated user, ordered by creation time. Requires JWT. |
| `POST` | `/api/companies/` | Create a company for the authenticated user. Requires JWT. |
| `GET` | `/api/companies/{public_id}/` | Retrieve one company. Requires JWT. |
| `PATCH` | `/api/companies/{public_id}/` | Partially update a company. Requires JWT. |
| `DELETE` | `/api/companies/{public_id}/` | Delete a company. Requires JWT; deletion is prevented while the company has associated jobs. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `public_id` | UUID | Required path parameter for detail operations; read-only in records. |
| `company_name` | String | Required on creation; optional on partial update; maximum 255 characters. |
| `owner` | UUID | Read-only; assigned from the authenticated user. |
| `created_at`, `updated_at` | Date-time | Read-only record timestamps. |

### Sites

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/sites/` | List sites owned by the authenticated user, ordered by creation time. Requires JWT. |
| `POST` | `/api/sites/` | Create a site for the authenticated user. Requires JWT. |
| `GET` | `/api/sites/{public_id}/` | Retrieve one site. Requires JWT. |
| `PATCH` | `/api/sites/{public_id}/` | Partially update a site. Requires JWT. |
| `DELETE` | `/api/sites/{public_id}/` | Delete a site. Requires JWT. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `public_id` | UUID | Required path parameter for detail operations; read-only in records. |
| `site_name` | String | Required on creation; optional on partial update; maximum 255 characters. |
| `icon_url` | URL | Optional on creation and update; may be blank or null. |
| `owner` | UUID | Read-only; assigned from the authenticated user. |
| `created_at`, `updated_at` | Date-time | Read-only record timestamps. |

### Jobs

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/jobs/` | List jobs owned by the authenticated user, newest first. Requires JWT. |
| `POST` | `/api/jobs/` | Create a job for a company owned by the authenticated user. Requires JWT. |
| `GET` | `/api/jobs/{public_id}/` | Retrieve one job. Requires JWT. |
| `PATCH` | `/api/jobs/{public_id}/` | Partially update a job. Requires JWT. |
| `DELETE` | `/api/jobs/{public_id}/` | Delete a job. Requires JWT; deletion is prevented while applications refer to it. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `public_id` | UUID | Required path parameter for detail operations; read-only in records. |
| `company` | UUID | Required on creation; optional on partial update. Must refer to a company owned by the user. |
| `site` | UUID or null | Optional on creation and update; if supplied, must refer to a site owned by the user. |
| `title` | String | Required on creation; optional on partial update; maximum 255 characters. |
| `description` | String or null | Optional; may be blank or null. |
| `workplace` | Enum string | Optional; values are `remote`, `hybrid`, `onsite`; defaults to `remote`. |
| `posting_url` | URL or null | Optional; may be blank or null. |
| `posted_on` | Date or null | Optional. |
| `owner` | UUID | Read-only; assigned from the authenticated user. |
| `created_at`, `updated_at` | Date-time | Read-only record timestamps. |

### Applications

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/applications/` | List the authenticated user's applications, newest submission date first. Requires JWT. Supports filters described below. |
| `POST` | `/api/applications/` | Create an application for a job owned by the authenticated user. Requires JWT. |
| `GET` | `/api/applications/{public_id}/` | Retrieve one application. Requires JWT. |
| `PATCH` | `/api/applications/{public_id}/` | Partially update an application or upload/replace its CV. Requires JWT. |
| `DELETE` | `/api/applications/{public_id}/` | Delete an application. Requires JWT. |
| `GET` | `/api/applications/{public_id}/cv/` | Download the application's stored CV. Requires JWT; the application must have a CV. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `public_id` | UUID | Required path parameter for detail and CV operations; read-only in records. |
| `job` | UUID | Required on creation; optional on partial update. Must refer to a job owned by the user. |
| `site` | UUID or null | Optional on creation and update; if supplied, must refer to a site owned by the user. |
| `submitted_on` | Date | Required on creation; optional on partial update; cannot be in the future. |
| `status` | Enum string | Optional; defaults to `applied`. Values: `applied`, `screening`, `initial interview`, `technical interview`, `project interview`, `offered`, `rejected`, `archived`, `withdrawn`. |
| `notes` | String | Optional. |
| `cv` | File | Optional write-only upload; PDF, DOC, DOCX or TXT, maximum 10 MB. |
| `owner` | UUID | Read-only; assigned from the authenticated user. |
| `created_at`, `updated_at` | Date-time | Read-only record timestamps. |
| `status` (query) | Enum string | Optional list query parameter; accepts the application status values listed above. |
| `submitted_from` | Date string (`YYYY-MM-DD`) | Optional list query parameter; inclusive lower date bound. |
| `submitted_to` | Date string (`YYYY-MM-DD`) | Optional list query parameter; inclusive upper date bound; cannot be earlier than `submitted_from`. |
| `company` | UUID | Optional list query parameter to filter by company. |

### Interviews

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/interviews/` | List interviews owned by the authenticated user, ordered by scheduled time. Requires JWT; supports an application filter. |
| `POST` | `/api/interviews/` | Create an interview for an application owned by the authenticated user. Requires JWT. |
| `GET` | `/api/interviews/{public_id}/` | Retrieve one interview. Requires JWT. |
| `PATCH` | `/api/interviews/{public_id}/` | Partially update an interview or upload/replace its recording. Requires JWT. |
| `DELETE` | `/api/interviews/{public_id}/` | Delete an interview. Requires JWT. |
| `GET` | `/api/interviews/{public_id}/recording/` | Download the interview's stored recording. Requires JWT; the interview must have a recording. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `public_id` | UUID | Required path parameter for detail and recording operations; read-only in records. |
| `application` | UUID | Required on creation; optional on partial update. Must refer to an application owned by the user. |
| `round_name` | String | Required on creation; optional on partial update; maximum 100 characters and cannot be blank. |
| `scheduled_at` | Date-time | Required on creation; optional on partial update. |
| `questions` | String | Optional; blank is allowed. |
| `notes` | String | Optional; blank is allowed. |
| `recording` | File | Optional write-only upload; valid MP4 or MKV, maximum 500 MB. |
| `has_recording` | Boolean | Read-only indicator of whether a recording is attached. |
| `created_at`, `updated_at` | Date-time | Read-only record timestamps. |
| `application` | UUID | Optional list query parameter to filter interviews by application. |

### Dashboard

| Method type | Endpoint | Description |
|---|---|---|
| `GET` | `/api/dashboard/` | Retrieve application statistics for the authenticated user. Requires JWT; no query or body fields. |

**Fields**

| Field | Data type | Description |
|---|---|---|
| `total_applications` | Integer | Total number of applications owned by the authenticated user. |
| `counts_by_status` | Object of integers | Application counts grouped by status. |
| `applications_per_week` | Array of objects | Application counts grouped by submission week. |
| `applications_per_week[].week_start` | Date | Start date of the week. |
| `applications_per_week[].count` | Integer | Number of applications submitted during that week. |

### API documentation

When the server is running:

- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- OpenAPI schema: `http://127.0.0.1:8000/schema/`
- ReDoc: `http://127.0.0.1:8000/redoc/`

## Requirements

- Python 3.10 or newer
- Docker with Docker Compose, or a PostgreSQL 16 instance
- Git

## Local setup

From the repository root:

1. Clone the repository and enter it:

   ```shell
   git clone https://github.com/cedrickdrice/job-tracking-api.git
   cd job-tracking-api
   ```

2. Create and activate a virtual environment.

   Windows PowerShell:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS or Linux:

   ```shell
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install Python dependencies:

   ```shell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create local environment configuration:

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   macOS or Linux:

   ```shell
   cp .env.example .env
   ```

   Generate a development secret key:

   ```shell
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   Set `DJANGO_SECRET_KEY` in `.env` to the generated value and review the PostgreSQL settings. The example values are for local development only. Do not commit or publish `.env` or use the example credentials in a deployed environment.

5. Start PostgreSQL. With Docker Compose, the project maps PostgreSQL to `127.0.0.1:5433`, matching the checked-in `.env.example`:

   ```shell
   docker compose up -d db
   ```

   If using an existing PostgreSQL server, update `POSTGRES_HOST` and `POSTGRES_PORT` in `.env` to match it.

6. Apply database migrations and create a user:

   ```shell
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```shell
   python manage.py runserver
   ```

The local API is available at `http://127.0.0.1:8000/`. Obtain a JWT pair by posting the new user's `username` and `password` as JSON to `/api/auth/token/`, then send the access token on protected requests:

```http
Authorization: Bearer <access-token>
```

To stop the local database container, run `docker compose down`. The named database volume is retained.

## Security and deployment

This repository is configured for local development and is not production-hardened. Before deployment, configure a strong secret key, set `DEBUG=0`, define appropriate `ALLOWED_HOSTS`, use secure database credentials and HTTPS, and arrange protected storage and backups for uploaded CVs and recordings. Do not expose personal application data or uploaded files publicly.
