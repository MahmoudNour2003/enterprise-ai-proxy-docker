# Enterprise AI Proxy & Automated n8n Invoice Extraction Stack

A production-ready Dockerized solution that exposes an OpenAI-compatible API for the ITI Enterprise AI provider and automatically deploys a pre-configured n8n workflow for **PDF Invoice Extraction**.

---

## 🏗️ Architecture Overview

```
Client (Postman / HTTP POST PDF)
            │
            ▼
n8n Container (Port 5678)
  └── Webhook Endpoint (/webhook/d11ede0e-9d6f-4b45-8ba7-bd833c8df652)
        │
        ├── Extract Text from PDF File
        │
        ├── AI Agent Node (Calls OpenAI Chat Model at http://enterprise-proxy:8000/v1)
        │
        ▼
Enterprise Proxy Container (Port 8000)
  │
  ├── System Prompt Extraction & Parameter Mapping
  ├── Automatic Preamble Stripping & JSON Sanitization
  │
  ▼
ITI Enterprise AI Provider API
  └── POST http://apiaccess.iti.net.eg/api/v1/student/chat
```

---

## 🔒 Security Note

> [!IMPORTANT]
> Never commit your actual `ITI_API_KEY` to Git! The `.gitignore` file automatically excludes `.env`.
> Always use `.env.example` as a template for setting up credentials on new deployments.

---

## 🚀 Quick Start Guide (for Team Members)

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd enterprise-ai-proxy-docker
```

---

### Step 2: Configure Environment Variables

Create a local `.env` file from `.env.example`:

```bash
cp .env.example .env
```

Open `.env` in any text editor and insert your actual `ITI_API_KEY`:

```env
# Enterprise AI Credentials
ITI_API_KEY=your_actual_iti_api_key_here
ITI_BASE_URL=http://apiaccess.iti.net.eg/api/v1
PORT=8000
MAX_RETRIES=1

# n8n Configuration
N8N_HOST=localhost
N8N_PORT=5678
WEBHOOK_URL=http://localhost:5678
N8N_ENCRYPTION_KEY=supersecretn8nkey12345
```

---

### Step 3: Launch with Docker Compose

Ensure **Docker Desktop** is open and running on your computer, then execute:

```bash
docker compose up -d
```

#### What happens automatically on startup:
- `enterprise-proxy` builds and exposes `http://enterprise-proxy:8000/v1` on an isolated container bridge network (`enterprise-net`).
- `n8n` waits for `enterprise-proxy` to be healthy.
- `n8n` automatically imports the pre-configured credentials and invoice extraction workflow, activates the webhook, and starts up.

---

## 📡 Testing the System

### Option A: Using Postman (Recommended)
1. **Method**: `POST`
2. **URL**: `http://localhost:5678/webhook/d11ede0e-9d6f-4b45-8ba7-bd833c8df652`
3. **Body**: Select `form-data` -> Key: `file` (Change key type to **File**) -> Value: Select your PDF invoice.
4. Click **Send**!

### Option B: Using curl
```bash
curl -X POST http://localhost:5678/webhook/d11ede0e-9d6f-4b45-8ba7-bd833c8df652 \
  -F "file=@/path/to/invoice.pdf"
```

---

## 🛠️ Management Commands

| Action | Command |
| :--- | :--- |
| **Check Container Status** | `docker compose ps` |
| **View Live Server Logs** | `docker compose logs -f` |
| **Stop Services** | `docker compose down` |
| **Rebuild Containers** | `docker compose up -d --build` |
