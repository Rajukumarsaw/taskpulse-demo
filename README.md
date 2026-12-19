# TaskPulse API

Lightweight task management service built with FastAPI.

## Environment Variables

Copy `.env.example` to `.env` before running:

| Variable | Default | Description |
| :--- | :--- | :--- |
| `PORT` | `8000` | Port the API listens on |
| `APP_ENV` | `development` | Runtime environment (`development` or `production`) |
| `EXPORT_BUCKET_NAME` | `""` | GCS bucket name for export (required for `/tasks/export`) |
| `MAX_EXPORT_ROWS` | `500` | Maximum row limit allowed for task exports |

## API Endpoints

### `GET /health`
Returns service health status.

### `GET /tasks`
Returns task list.

**Query Parameters:**
- `status` (optional string): Filter tasks by status (`open` or `done`).

### `POST /tasks`
Creates a new task.

**Request Body:**
```json
{
  "title": "Ship hackathon demo",
  "priority": "medium"
}
```
* `priority` (optional string, choices: `"low"`, `"medium"`, `"high"`, default: `"medium"`)

### `POST /tasks/export`
Exports tasks up to the specified limit to the configured GCS bucket. Returns export metadata. Requires `EXPORT_BUCKET_NAME` to be configured.

**Query Parameters:**
- `limit` (optional integer, default: `100`, max allowed: `MAX_EXPORT_ROWS`).

**Response:**
```json
{
  "bucket": "my-export-bucket",
  "exported_count": 2,
  "max_allowed": 500
}
```

## Local Setup

```bash
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```