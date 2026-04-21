# 🎓 Campus SkillSwap

**Campus SkillSwap** is a community-driven web platform designed for students to share, trade, and discover skills within their campus. Whether you are a coding wizard, a language enthusiast, or a guitar pro, this platform connects you with peers who want to learn what you know.

## 🚀 Features

- **User Authentication:** Secure registration and login for students.
- **Skill Listings:** Users can create detailed listings for the skills they offer, including descriptions, pricing (or swap options), and contact preferences.
- **Categorized Search:** Browse skills by categories with intuitive emoji icons (e.g., 💻 Tech, 🎨 Design, 🎸 Music).
- **Booking System:** Send requests to other users to book their services or propose a skill swap.
- **Reviews & Ratings:** Built-in feedback system to maintain a high-quality community experience.
- **Dashboard:** A centralized hub to manage your listings and incoming/outgoing requests.

## 🛠️ Tech Stack

- **Backend:** [Django 6.0](https://www.djangoproject.com/)
- **Database:** SQLite (Development)
- **Frontend:** HTML5, CSS3 (Vanilla), Django Templates
- **Environment:** Python 3.x

## 📦 Installation & Setup

To get this project running locally, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vitalii123-baylor/django2project.git
   cd django2project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **(Optional) Seed the database:**
   If a seed script is provided:
   ```bash
   python seed_data.py
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
   Visit `http://127.0.0.1:8000/` in your browser.

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

## 📝 License

This project is licensed under the MIT License.
