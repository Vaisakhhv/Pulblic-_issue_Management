# PublicTrack – Public Issue Resolution and Tracking Management System

A web-based application developed using Python and Django to help citizens report public issues, track complaint progress, and improve communication between citizens, administrators, and department staff.

## 📌 Project Overview

PublicTrack is designed to simplify the process of reporting and resolving public issues such as:

- Road damage
- Streetlight failures
- Waste management
- Water supply problems
- Drainage issues

Citizens can submit complaints with descriptions, locations, and images. Administrators can manage complaints and assign them to departments. Department staff can update complaint statuses, allowing citizens to track the progress.

## ✨ Features

### 👤 Citizen Module
- Citizen registration and login.
- Submit public complaints.
- Upload complaint images.
- View submitted complaints.
- Track complaint status.
- View complaint priority.

### 🛠️ Admin Module
- Manage citizen complaints.
- Manage complaint categories.
- Create and manage departments.
- Assign complaints to departments.
- Manage complaint groups.
- Monitor complaint priorities.

### 🏢 Department Staff Module
- Staff login with automatic dashboard redirection.
- View assigned complaints.
- View complaint priorities.
- Update complaint status.
- Manage complaint progress.

### 🚨 Complaint Grouping and Priority System

Similar complaints from the same category and location are grouped together.

The system automatically increases priority based on the number of reports.

| Number of Reports | Priority |
|---|---|
| 1–2 | Low |
| 3–5 | Medium |
| 6 or more | High |

High-priority complaints are displayed first to help departments identify important public issues.

## 💻 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| Django 5.0 | Web framework |
| MariaDB | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5.3 | Responsive user interface |
| Bootstrap Icons | Icons |
| JavaScript | Frontend support |

## 📂 Project Structure

```text
Public_Issue_Management/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── __init__.py
│
├── users/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── users/
│           ├── login.html
│           └── register.html
│
├── complaints/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── admin.py
│   ├── urls.py
│   └── templates/
│       └── complaints/
│
├── media/
│   └── complaint_images/
│
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Public_Issue_Management
```

### 3. Create a Virtual Environment

```bash
python -m venv venv312
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv312\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install django==5.0.14 pymysql pillow
```

### 6. Database Configuration

- Install and open XAMPP.
- Start Apache and MySQL.
- Create a MariaDB database named `public_issue_db`.
- Configure the database connection in `config/settings.py`.
- Use the database port configured in your MariaDB installation.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

**Application:** http://127.0.0.1:8000/

**Admin Panel:** http://127.0.0.1:8000/admin/

## 🔄 Project Workflow

1. Citizen registers and logs in.
2. Citizen submits a public complaint.
3. The system groups similar complaints based on category and location.
4. Complaint priority is calculated automatically.
5. Administrator assigns the complaint to a department.
6. Department staff views assigned complaints.
7. Staff updates the complaint status.
8. Citizen tracks the latest complaint progress.

## 🎯 Project Objective

The main objective of PublicTrack is to provide a simple and transparent platform for reporting public issues, monitoring complaint progress, and improving the efficiency of public issue resolution.

## 👨‍💻 Developer

**Developed by:** Vaisakh V

**Project Title:** Public Issue Resolution and Tracking Management System

**Framework:** Django

**Language:** Python

---

*PublicTrack – Making Public Issue Reporting and Tracking Easier.*