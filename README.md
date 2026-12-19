# TaskPulse API

Lightweight task management service built with FastAPI.

## Environment Variables

Copy `.env.example` to `.env` before running:

| Variable | Default | Description |
| :--- | :--- | :--- |
| `PORT` | `8000` | Port the API listens on |
| `APP_ENV` | `development` | Runtime environment (`development` or `production`) |

## API Endpoints

### `GET /health`
Returns service health status.

### `GET /tasks`
Returns all tasks.

### `POST /tasks`
Creates a new task.

**Request Body:**
```json
{
  "title": "Ship hackathon demo"
}
```

## Local Setup

```bash
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```