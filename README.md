# 🌾 Field Updates Hub

A community platform for agricultural professionals to share and discover field intelligence: pest alerts, weather observations, crop conditions, fertilizer recommendations, and farming insights.

![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge\&logo=django)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge\&logo=tailwind-css\&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge\&logo=sqlite\&logoColor=white)
![HTMX](https://img.shields.io/badge/HTMX-3366CC?style=for-the-badge\&logo=htmx\&logoColor=white)

---

## 📋 Table of Contents

* [Features](#features)
* [Tech Stack](#tech-stack)
* [Bonus Features](#bonus-features)
* [Project Structure](#project-structure)
* [Setup Instructions](#setup-instructions)
* [Usage Guide](#usage-guide)
* [API Endpoints](#api-endpoints)
* [Testing](#testing)
* [Screenshots](#screenshots)
* [Submission Information](#submission-information)

---

## ✨ Features

### Core Requirements

* ✅ **User Authentication**

  * Registration with email confirmation
  * Secure login/logout functionality
  * Password protection

* ✅ **Field Updates (CRUD)**

  * Create new field updates with title, message, and category
  * Read/view all updates in reverse chronological order
  * Update/edit your own posts
  * Delete your own posts with HTMX (no page reload)
  * Categories: Pest Alert, Weather Observation, Crop Condition, Fertilizer Tip, General Insight

* ✅ **Public Feed**

  * Homepage displays all updates from all users
  * Sorted by newest first
  * Pagination (10 posts per page)
  * Search functionality across titles and messages

* ✅ **User Profiles**

  * View all updates by a specific user
  * Display user name and email
  * Total post count shown
  * Profile privacy (only edit/delete your own)

---

## 🎯 Bonus Features

* ✅ **Image Uploads** — Attach images to field updates
* ✅ **HTMX Integration** — Delete posts without page reload
* ✅ **Search & Filter** — Search through all updates
* ✅ **Pagination** — Efficient browsing of many posts
* ✅ **Seed Data** — Sample users and posts with generated images
* ✅ **Responsive Design** — Works on mobile, tablet, and desktop
* ✅ **Email Confirmation** — Real email verification flow (prints to console in dev)

---

## 🛠 Tech Stack

| Technology         | Purpose                                   |
| ------------------ | ----------------------------------------- |
| **Django 4.2**     | Backend web framework                     |
| **SQLite**         | Database (lightweight, file-based)        |
| **Tailwind CSS**   | Styling and responsive design             |
| **django-allauth** | Authentication with email confirmation    |
| **django-htmx**    | Dynamic interactions without full reloads |
| **Pillow**         | Image processing and handling             |
| **HTML5**          | Structure                                 |
| **Python 3.9+**    | Programming language                      |

---

## 📁 Project Structure

```
field_hub/
├── manage.py
├── field_hub/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── updates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── profile.html
│   │   ├── update_form.html
│   │   ├── update_confirm_delete.html
│   │   └── account/
│   │       ├── login.html
│   │       └── signup.html
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   └── migrations/
│       └── __init__.py
├── media/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Setup Instructions

### Prerequisites

* Python 3.9 or higher
* pip (Python package manager)
* Git (optional, for version control)

### Step-by-Step Installation

#### 1. Clone or download the project

```bash
git clone https://github.com/yourusername/field-hub.git
cd field_hub
```

#### 2. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Apply migrations

```bash
python manage.py makemigrations updates
python manage.py migrate
```

#### 5. Seed the database (optional)

```bash
python manage.py seed_data
```

This creates:

* 3 test users: **farmer1, farmer2, farmer3**
  Password: `password123`
* 9 sample field updates with generated images
* 5 category-based sample images

#### 6. Run the development server

```bash
python manage.py runserver
```

#### 7. Access the application

Open your browser and navigate to:

```
http://127.0.0.1:8000
```

---

## 📖 Usage Guide

### For Visitors (Non-authenticated)

* View the public feed of all field updates
* Search through updates
* View user profiles
* Register for an account

### For Registered Users

#### Registration

1. Click **Sign Up** in the navigation bar
2. Fill in username, email, and password
3. Check terminal for email confirmation link (in development)
4. Click the link to verify your email

#### Creating a Post

1. Log in to your account
2. Click **New Post**
3. Fill in title, message, and category
4. Optionally upload an image
5. Click **Save**

#### Managing Your Posts

* Find your posts in the feed or your profile
* Click **Edit** to modify
* Click **Delete** (HTMX-enabled — no reload)
* Confirm deletion in the modal

#### Viewing Others' Posts

* Browse the main feed
* Click usernames to view profiles
* Use search to find content

#### Logout

* Click **Logout** in the navigation bar

---

## 🔗 API Endpoints

| URL                        | Method   | Description                | Authentication |
| -------------------------- | -------- | -------------------------- | -------------- |
| `/`                        | GET      | Home feed with all updates | Public         |
| `/profile/<username>/`     | GET      | View user profile          | Public         |
| `/update/new/`             | GET/POST | Create new update          | Required       |
| `/update/<int:pk>/edit/`   | GET/POST | Edit an update             | Owner only     |
| `/update/<int:pk>/delete/` | POST     | Delete an update           | Owner only     |
| `/accounts/login/`         | GET/POST | User login                 | Public         |
| `/accounts/signup/`        | GET/POST | User registration          | Public         |
| `/accounts/logout/`        | POST     | User logout                | Required       |
| `/accounts/confirm-email/` | GET      | Email confirmation         | Public         |

---

## 🧪 Testing

Run the following to verify your installation:

```bash
# Check server
python manage.py runserver

# Verify migrations
python manage.py showmigrations

# Seed data
python manage.py seed_data

# Test endpoint
curl http://127.0.0.1:8000
```

---

## 📸 Screenshots

*Add screenshots after capturing them.*

* Home Feed — `screenshots/home-feed.png`
* Create Post Form — `screenshots/create-post.png`
* User Profile — `screenshots/user-profile.png`
* Login Page — `screenshots/login.png`
* Mobile View — `screenshots/mobile-view.png`

---

## 📝 Submission Information

**Project:** Field Updates Hub — SmartKing Agriculture Coding Challenge
**Candidate:** Munashe
**Date:** February 2026

### Evaluation Criteria Met

* ✅ All CRUD operations work correctly
* ✅ Clean, readable, well-organized code
* ✅ Consistent use of brand colors (green theme)
* ✅ Intuitive navigation
* ✅ Clear README with setup instructions
* ✅ Bonus features: HTMX, image uploads, search, pagination
