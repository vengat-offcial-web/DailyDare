# ⚡ Daily Dare — Gamified Self-Improvement & Micro-Challenge Platform

![Daily Dare Banner](https://img.shields.io/badge/Daily%20Dare-Self--Improvement-7C3AED?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?style=for-the-badge&logo=django&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla%20ES6-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Vercel](https://img.shields.io/badge/Deploy-Vercel%20Planned-000000?style=for-the-badge&logo=vercel&logoColor=white)

**Daily Dare** is a gamified self-improvement and micro-challenge web application that presents users with daily real-world tasks across categories like **Fitness**, **Mind**, **Focus**, **Fun**, and **Wellness**, rewarding them with XP and level progression upon completion within a strict countdown time limit.

---

## ✨ Features & Key Modules

### 🎯 Challenge & Gamification Engine
- **🎲 Challenge Engine (`/`)**: Fetches random real-world dares from MySQL using Django ORM (`Challenge.objects.order_by('?').first()`) and cycles to a new challenge when skipped (`NEXT DARE`) or given up.
  - **5 Core Categories**: `FITNESS`, `MIND`, `FOCUS`, `FUN`, and `WELLNESS`.
  - **Difficulty Tiers**: `Easy`, `Medium`, and `Hard` with configurable point rewards and time limits.
- **⏱️ Live Countdown Timer (`/active/<challenge_id>/`)**: Displays a real-time reverse clock in `MM:SS` format once a challenge starts.
  - **DOM Sync**: Reads the HTML5 `data-seconds` attribute on `#timer` (`time_limit * 60`) and updates `innerText` every second via `setInterval()` in `dare/static/js/timer.js`.
- **🔒 Anti-Cheat Lock**: Prevents users from immediately clicking `COMPLETE` to farm XP without actually completing the real-world task.
  - **Initial Lock State**: Disables `#complete-btn` (`LOCKED`, `pointerEvents: none`, `opacity: 0.4`) while more than 30 seconds remain.
  - **Final 30s Urgency Unlock**: Unlocks `#complete-btn` (`COMPLETE`) and highlights `#timer` in red alert styling during the final 30 seconds.
- **💥 Auto-Fail System (`/giveup/<challenge_id>/`)**: Automatically marks an expired dare as `FAILED` when the countdown hits `00:00`.
  - **Timeout Redirect**: Executes `clearInterval()` followed by a `window.location.href` redirect to the `giveup_dare` endpoint.
- **🏆 XP & Level System *(In Progress)***: Aggregates points from completed challenges to compute live player XP and level upgrades.
  - **ORM Calculation**: Uses `aggregate(Sum('challenge__points'))` with `level = (total_xp // 100) + 1`, displayed in the header badges across `home.html` and `active_dare.html`.

---

## ⚙️ Core Architecture Breakdown

| Module | Functionality | Technical Implementation |
| :--- | :--- | :--- |
| **🎲 Challenge Engine** | Fetches random challenges and cycles to a new dare when skipped or given up | Django ORM (`order_by('?')`), relational `Challenge` & `UserChallenge` models |
| **⏱️ Live Countdown Timer** | Displays a real-time reverse clock in `MM:SS` format once a challenge starts | HTML5 `data-seconds` attribute paired with JS `setInterval()` & `innerText` updates |
| **🔒 Anti-Cheat Lock** | Blocks instant `COMPLETE` clicks to prevent XP farming | Disables button interaction (`pointerEvents: none`, lowered `opacity`); unlocks with red alert timer in the final 30 seconds |
| **💥 Auto-Fail System** | Automatically marks the dare as failed if the timer reaches `00:00` | JS `clearInterval()` followed by a `window.location.href` redirect to `giveup_dare` |
| **🏆 XP & Level System** | Aggregates points from completed challenges for XP and level progression | Django ORM `aggregate(Sum('challenge__points'))` with `level = (total_xp // 100) + 1` |

---

## 🛠️ Technology Stack

| Layer | Technologies Used |
| :--- | :--- |
| **🐍 Backend Core** | Python, Django (`project/settings.py`, `dare/views.py`, Django ORM & Admin) |
| **🗄️ Database** | MySQL (`dailydare` on `localhost:3306`, `django.db.backends.mysql`) |
| **🎨 Frontend UI** | HTML5 Templates (`home.html`, `active_dare.html`), CSS3 (`home.css`, `active_dare.css`) |
| **⚡ Client Logic** | Vanilla JavaScript (`dare/static/js/timer.js` — DOM manipulation & timer control) |
| **🚀 Version Control & Hosting** | Git, GitHub, Vercel *(Deployment planned in Phase 5)* |

---

## 📐 Architecture & Project Structure

Daily Dare follows Django's MVT (Model-View-Template) architecture with dedicated static assets for challenge cards, active timer styling, and anti-cheat countdown behavior:

```
DailyDare/
├── .gitignore
├── manage.py                       # Django CLI entry point
├── dare/                           # Core Daily Dare application
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py         # Initial Challenge & UserChallenge schema
│   ├── static/
│   │   ├── css/
│   │   │   ├── active_dare.css     # Active countdown & urgency styling
│   │   │   └── home.css            # Featured dare card & header badge styles
│   │   └── js/
│   │       └── timer.js            # Countdown, anti-cheat lock & auto-fail logic
│   ├── templates/
│   │   ├── active_dare.html        # Live challenge view with #timer & controls
│   │   └── home.html               # Random dare card, ACCEPT / NEXT DARE actions
│   ├── admin.py                    # Registers Challenge & UserChallenge in Admin
│   ├── apps.py                     # DareConfig app configuration
│   ├── models.py                   # Challenge & UserChallenge relational models
│   ├── tests.py                    # Application test module
│   ├── urls.py                     # App-level URL routes
│   └── views.py                    # Home, accept, active, complete & giveup views
└── project/                        # Django project configuration
    ├── __init__.py
    ├── asgi.py                     # ASGI entry point
    ├── settings.py                 # MySQL DB, static & app configuration
    ├── urls.py                     # Root URL routing (/ and /admin/)
    └── wsgi.py                     # WSGI entry point
```

---

## 🗄️ Data Models & URL Endpoints

### 📊 Database Models (`dare/models.py`)
- **📌 `Challenge`**: `title`, `description`, `difficulty` (`Easy`, `Medium`, `Hard`), `category` (`FITNESS`, `MIND`, `FOCUS`, `FUN`, `WELLNESS`), `time_limit` (minutes), `points` (XP reward).
- **🔗 `UserChallenge`**: `user` (`ForeignKey` to `User`), `challenge` (`ForeignKey` to `Challenge`), `status` (`IN_PROGRESS`, `COMPLETED`, `FAILED`), `active_at` (`DateTimeField`).

### 🌐 URL Routes (`dare/urls.py` & `project/urls.py`)

| Endpoint | View Function | Purpose |
| :--- | :--- | :--- |
| **`/`** | `views.home` | Renders a random featured challenge on `home.html` |
| **`/accept/<int:dare_id>/`** | `views.accept_dare` | Creates an `IN_PROGRESS` `UserChallenge` and starts the timer |
| **`/active/<int:challenge_id>/`** | `views.active_dare` | Renders `active_dare.html` with `remaining_seconds` |
| **`/complete/<int:challenge_id>/`** | `views.complete_dare` | Marks the `UserChallenge` as `COMPLETED` and returns home |
| **`/giveup/<int:challenge_id>/`** | `views.giveup_dare` | Marks the `UserChallenge` as `FAILED` (manual give up or timeout) |
| **`/admin/`** | `admin.site.urls` | Django Admin interface for managing challenges and user attempts |

---

## 🗺️ Project Roadmap & Current Status

- **✅ Phase 1: Core Setup & Database *(Completed)***
  - Configured the Django project structure (`project`), MySQL database integration (`dailydare`), and static asset directories (`css`, `js`).
  - Created `Challenge` (`title`, `description`, `category`, `difficulty`, `time_limit`, `points`) and `UserChallenge` (`IN_PROGRESS`, `COMPLETED`, `FAILED`) models with customized Django Admin views.
- **✅ Phase 2: Active Dare & Anti-Cheat Engine *(Completed)***
  - Built the Accept, Complete, and Give Up workflow in `dare/views.py`.
  - Implemented the Vanilla JS countdown timer (`dare/static/js/timer.js`) featuring initial button locking (`LOCKED`), final 30-second unlock with red urgency styling, and automatic timeout failure.
- **🚧 Phase 3: Gamification — XP & Levels *(In Progress)***
  - Dynamically computing `total_xp` and `level` from completed MySQL records.
  - Rendering live level and XP badges in the application header across `home.html` and `active_dare.html`.
- **⏳ Phase 4: Authentication & User Stats *(Upcoming)***
  - Implementing user registration, login, and logout (`django.contrib.auth`).
  - Securing views with `@login_required` for isolated per-user progress tracking.
  - Adding a user history/stats view showing completed and failed challenge counts.
- **🚀 Phase 5: Final Polish & Deployment *(Upcoming)***
  - Handling edge cases (empty challenge pools, duplicate submissions).
  - Finalizing documentation for GitHub and deploying the live application on Vercel.

---

## 🚀 Getting Started & Local Installation

### Prerequisites
- **🐍 Python**: `3.10+` recommended
- **🗄️ MySQL Server**: Running locally on `localhost:3306`

### Installation Steps

1. **Clone the repository**:
   ```bash
   git clone https://github.com/vengat-offcial-web/DailyDare.git
   cd DailyDare
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django mysqlclient
   ```

4. **Configure MySQL**:
   - Create a database named `dailydare` in MySQL and verify your credentials in `project/settings.py`.

5. **Apply migrations & create an admin account**:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Start the development server**:
   ```bash
   python manage.py runserver
   ```
   Add challenges at `http://127.0.0.1:8000/admin/` and open `http://127.0.0.1:8000/` in your browser.
