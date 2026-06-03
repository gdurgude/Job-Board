# DevJobs - Developer Job Board 🚀

A full-stack job board web application built with Django where developers can browse, search, and save job listings.

## Features
- 🔍 Search and filter jobs by title, company and job type
- 👤 User authentication — register, login, logout
- 🔖 Save and bookmark jobs to your personal list
- 🛠️ Admin panel to manage job listings
- 📱 Clean responsive UI

## Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)

## How to Run
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create admin account: `python manage.py createsuperuser`
7. Run server: `python manage.py runserver`
8. Open `http://127.0.0.1:8000`

## Admin Panel
Access the admin panel at `/admin` to manage job listings.