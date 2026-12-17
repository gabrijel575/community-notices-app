# Community Notices App

A web application built with Django and Pico CSS where community members can post, browse, search, and manage local notices, listings, and announcements.

## Features

- **User Authentication:** Registration, login, and logout functionality.
- **Public Notice Board:** Displays approved community notices sorted by newest first.
- **Notice Management:** Users can create, edit, and delete their own notices (including image uploads).
- **Moderation Workflow:** New and edited notices require staff approval before appearing on the public board, with a pending-approval counter visible to staff users.
- **Search & Filtering:** Search notices by title, description, category, or location on both the public board and the user's personal dashboard (`My Notices`).
- **Responsive UI:** Styled with Pico CSS.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, Django Templates, Pico CSS (v2)
- **Database:** SQLite (default Django setup)

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/gabrijel575/community-notices-app.git
   cd community-notices-app
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Linux/macOS:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django pillow
   ```
   *(Or run `pip install -r requirements.txt`)*

4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (for approving notices via Django Admin):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
   Open `http://127.0.0` in your browser.
