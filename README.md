# 🌍 AI Travel Agent System

A professional, multi-platform AI-powered travel agency system with RAG, LangGraph, and real-time chat capabilities.

## 🚀 Features

- **AI Travel Agent**: Uses OpenAI GPT-4o with LangGraph for intelligent conversations
- **Multi-Platform Support**: Website Chat Widget, WhatsApp Business, Instagram Messaging
- **RAG System**: Semantic search with PGVector using OpenAI embeddings
- **Complete CRM**: Customers, Programs, Reservations, Hotels, Offers
- **Admin Dashboard & Auth**: JWT, role-based access control
- **Realistic Sample Data**: Seed script generates 100 programs, 200 FAQs, 50 hotels, and more!

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL + pgvector
- **AI**: OpenAI GPT-4o, LangGraph, LangChain
- **Frontend**: HTML/CSS/JS
- **Deployment**: Docker, Docker Compose

## 📦 Quick Start with Docker

1. **Clone & Configure**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

2. **Start Services**
   ```bash
   docker compose up --build
   ```

3. **Seed Sample Data (Optional)**
   ```bash
   cd backend
   python seed.py
   ```

4. **Access the App**
   - API Docs: http://localhost:8000/docs
   - Chat Widget: Open `frontend/chat-widget/index.html`

---

## 🌐 إرشادات رفع المشروع على GitHub

1. **Initialize Git Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AI Travel Agent System"
   ```

2. **Create Repository on GitHub**
   - Go to github.com and create a new repo
   - Follow the instructions to push your code

---

## 🚀 إرشادات رفع المشروع على VPS (Ubuntu Server)

### 1. المتطلبات الأساسية
- VPS يعمل Ubuntu 22.04 أو أحدث
- Domain Name (اختياري لكن موصى به)
- SSH access إلى الـ VPS

### 2. تثبيت Docker و Docker Compose على VPS
```bash
# Update packages
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Add user to docker group
sudo usermod -aG docker $USER

# Install Docker Compose
sudo apt install docker-compose-plugin -y

# Verify installation
docker --version
docker compose version
```

### 3. رفع الكود على VPS
```bash
# Clone from GitHub (or upload via SFTP)
git clone https://github.com/your-username/aitravelagent.git
cd aitravelagent

# Copy .env file and configure it
cp .env.example .env
nano .env  # وضعه OPENAI_API_KEY و SECRET_KEY
```

### 4. تشغيل المشروع
```bash
# Start services
docker compose up -d --build

# Seed sample data (optional)
docker compose exec api python seed.py

# Check logs
docker compose logs -f
```

### 5. إعداد Nginx كـ Reverse Proxy (اختياري لكن موصى به)
```bash
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/aitravelagent
```

أضف هذا المحتوى (غير domain.com باسمك):
```nginx
server {
    listen 80;
    server_name domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

ثم:
```bash
sudo ln -s /etc/nginx/sites-available/aitravelagent /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 6. الحصول على شهادة SSL مجانية مع Let's Encrypt
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d domain.com
```

---

## 🏗️ Project Structure

```
AITravelAgent/
├── backend/
│   ├── app/
│   │   ├── api/           # REST API endpoints
│   │   ├── core/          # Config & security
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── services/      # Business logic
│   │   ├── agents/        # LangGraph AI Agent
│   │   └── db/            # Database setup
│   └── seed.py            # Data seeding script (easy to run!)
├── frontend/
│   └── chat-widget/       # Website chat widget
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 🎯 API Endpoints

| Endpoint                          | Description                     |
|----------------------------------|---------------------------------|
| `POST /api/auth/login`           | User login                     |
| `GET /api/customers`             | List all customers            |
| `GET /api/programs`              | List all travel programs      |
| `POST /api/chat`                 | Send message to AI agent      |

## 📝 Admin User

Default credentials (from seed data):
- **Username**: `admin`
- **Password**: `admin123`

## 🔧 Configuration

All configuration is done via `.env` file:

```env
DATABASE_URL=postgresql://user:password@db:5432/aitravelagent
OPENAI_API_KEY=sk-...
SECRET_KEY=your-secret-key
```

## 📄 License

MIT
