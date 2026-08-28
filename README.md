# Blog Management System

A full-stack blog management system built with **Django REST Framework** (backend) and **Next.js 15 + Tailwind CSS** (frontend).

---

## Features

- **Admin** can create and manage users
- **Users** can log in with username **or email**
- **Authenticated users** can create, view, edit, and delete their own blog posts
- **All users** can view blog posts created by others
- **Authenticated users** can add, edit, and delete their own comments
- **Role-based access control**: owners can only modify their own content; admins have full access
- **JWT authentication** with access/refresh tokens
- **Dark / Light theme** toggle
- **Form validation** (frontend and backend)
- **Animated success/error notifications**

---

## Project Structure

```
blog_management_system/
├── backend/          # Django REST Framework API
│   ├── blog/         # Main app (models, views, serializers, permissions)
│   ├── config/       # Django project settings and URLs
│   ├── .env          # Environment variables (DB credentials)
│   ├── manage.py
│   └── requirements.txt
└── frontend/         # Next.js 15 app
    ├── src/
    │   ├── app/      # Pages (login, blogs, post, create-user)
    │   └── components/ # Sidebar, ThemeToggle
    ├── .env.local
    └── package.json
```

---

## Backend Setup

### Prerequisites
- Python 3.10+
- MySQL server running locally

### 1. Navigate to the backend directory
```bash
cd blog_management_system/backend
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
Edit `.env` to match your MySQL credentials:
```env
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=blog
DB_USERNAME=root
DB_PASSWORD=
```

### 4. Create the MySQL database
```bash
mysql -u root -e "CREATE DATABASE IF NOT EXISTS blog;"
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create seed users (admin + test users)
```bash
python create_users.py
```

Default credentials:
| Username | Password  | Role  |
|----------|-----------|-------|
| admin    | admin123  | Admin |
| user1    | user123   | User  |
| user2    | user234   | User  |

### 7. Start the development server
```bash
python manage.py runserver 8000
```

The API will be available at `http://127.0.0.1:8000/api/`

---

## Frontend Setup

### Prerequisites
- Node.js 18+

### 1. Navigate to the frontend directory
```bash
cd blog_management_system/frontend
```

### 2. Install dependencies
```bash
npm install
```

### 3. Configure environment variables
Create `.env.local` in the `frontend/` directory:
```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api
```

### 4. Start the development server
```bash
npm run dev
```

The app will be available at `http://localhost:3000`

---

## API Endpoints

| Method | Endpoint | Access |
|--------|----------|--------|
| POST | `/api/token/` | Public — login with username or email |
| POST | `/api/token/refresh/` | Public |
| GET | `/api/posts/` | Authenticated |
| POST | `/api/posts/` | Authenticated |
| GET | `/api/posts/:id/` | Authenticated |
| PUT | `/api/posts/:id/` | Owner or Admin |
| DELETE | `/api/posts/:id/` | Owner or Admin |
| GET | `/api/comments/` | Authenticated |
| POST | `/api/comments/` | Authenticated |
| PUT | `/api/comments/:id/` | Owner or Admin |
| DELETE | `/api/comments/:id/` | Owner or Admin |
| GET | `/api/users/` | Admin only |
| POST | `/api/users/` | Admin only |
| GET | `/api/users/me/` | Authenticated |

---

## Database Design

```
auth_user (Django built-in)
    id, username, email (unique), password (hashed), is_staff

Post
    id, title, content, author (FK → auth_user), created_at, updated_at

Comment
    id, content, post (FK → Post), author (FK → auth_user), created_at, updated_at
```

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Backend Framework | Django 5.2 + Django REST Framework |
| Authentication | SimpleJWT (JWT access + refresh tokens) |
| Database | MySQL (via PyMySQL) |
| Frontend Framework | Next.js 15 (App Router) |
| Styling | Tailwind CSS v4 |
| HTTP Client | Native fetch (with auth interceptor) |
| Theme | Dark/Light toggle (CSS class-based) |
"# blog_management" 
