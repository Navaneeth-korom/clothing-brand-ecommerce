# LUMINA — E-Commerce Clothing Store & AI Shopping Assistant

**Live Demo:** [https://lumina-hej6.onrender.com](https://lumina-hej6.onrender.com)

LUMINA is a full-stack e-commerce web application built with Django and PostgreSQL, featuring a database-driven product catalog, session/user shopping cart, atomic inventory checkout validation, and an integrated AI shopping assistant powered by Django REST Framework and the Groq API.

---

## Key Features

- **Product Catalog & Filtering:** Category-based browsing and keyword product search backed by PostgreSQL.
- **Shopping Cart & Atomic Checkout:** End-to-end cart management and order placement wrapped in Django's `transaction.atomic()` to validate stock levels and prevent overselling during concurrent checkouts.
- **AI Shopping Assistant:** REST API endpoint (`/chatbot/api/message/`) built with Django REST Framework (`@api_view`, `Serializer` validation, and custom `ChatbotServiceError` handling) integrated with Groq (`openai/gpt-oss-120b`) for real-time product recommendations and customer queries.
- **Authentication & Access Control:** User registration, login, and protected chatbot/account routes (`@login_required`).
- **Cloud Deployment:** Deployed on Render with PostgreSQL configured via `dj-database-url` and environment-based secret management.

---

## Tech Stack

- **Backend:** Python, Django, Django REST Framework (DRF)
- **Database:** PostgreSQL (`dj-database-url`, `psycopg`)
- **AI Integration:** Groq Chat Completions API (`openai/gpt-oss-120b`)
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render

---

## Demo Account
- **Username:** `demoUser`
- **Password:** `demopass123`

