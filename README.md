# 🚀 Chaos Ticket System
A modern **Microservices** architecture for high-load ticket processing, orchestrated via Docker Compose.
🚦 **Gateway (Nginx):** Central entry point acting as a reverse proxy and serving the static UI.
🔐 **Auth Service (Node.js + Redis):** Handles session tracking and system health monitoring.
🎫 **Booking API (Python + RabbitMQ):** High-performance REST API that queues booking requests instantly.
⚙️ **Worker (Go):** Asynchronous background worker processing tickets from the queue.
🌐 **Frontend:** Lightweight HTML/JS dashboard with **i18n** support for 5 languages (EN, BG, DE, FR, ES).
📦 **Infrastructure:** Fully containerized setup including Postgres, Redis, and RabbitMQ in a private network.
🚀 **Quick Start:** Run `docker compose up -d --build` and visit `http://localhost`.
