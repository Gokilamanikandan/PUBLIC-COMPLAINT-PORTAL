# 🏛️ Public Complaint Portal

### Digital Public Grievance Management System

A web-based public complaint management application that helps citizens register complaints, track complaint status, and access grievance-related services. It provides user registration, login, complaint submission, complaint tracking, and administrator management using Python, FastAPI, HTML, CSS, and JavaScript.

## 🚀 Project Overview

Public Complaint Portal is designed to simplify the process of registering and managing public complaints through a centralized digital platform.

Citizens can register and log in, submit complaints regarding public issues, view their complaint details, and monitor complaint progress. Administrators can access the admin dashboard to review complaints and update their status.

The project aims to improve communication between citizens and administrators while promoting transparency, accessibility, and efficient public grievance management.

## ✨ Key Features

- 🔐 **User Authentication** – User registration and login functionality.
- 📝 **Complaint Registration** – Submit public complaints with relevant details.
- 📋 **Complaint Management** – View and manage submitted complaints.
- 🔍 **Complaint Tracking** – Track complaint progress and status.
- 👤 **User Dashboard** – Access user-related complaint information.
- 🛡️ **Admin Dashboard** – Manage and review registered complaints.
- 🔄 **Status Updates** – Update complaint status through the admin interface.
- 📞 **Contact Information** – Provide contact-related information through the website.
- 🌐 **Web Interface** – User-friendly frontend with HTML, CSS, and JavaScript.
- ⚡ **Backend API** – Handle application requests using FastAPI.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend web framework |
| Uvicorn | ASGI application server |
| HTML5 | Web page structure |
| CSS3 | Frontend styling and design |
| JavaScript | Frontend functionality |
| Jinja2 | HTML template rendering |
| SQLAlchemy | Database ORM and management |
| SQLite | Database storage (if configured) |
| Python-Multipart | Form and file upload handling |

## 📂 Project Structure

```text
Public-Complaint-Portal/
│
├── public_complaint_portal/
│   │
│   ├── backend/
│   │   ├── main.py
│   │   └── complaint.py
│   │
│   └── frontend/
│       │
│       ├── templates/
│       │   ├── index.html
│       │   ├── login.html
│       │   ├── register.html
│       │   ├── dashboard.html
│       │   ├── complaint.html
│       │   ├── tracking.html
│       │   ├── admin.html
│       │   ├── about.html
│       │   └── contact.html
│       │
│       ├── css/
│       │   └── style.css
│       │
│       └── js/
│           ├── api.js
│           └── app.js
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Public-Complaint-Portal.git
```

### 2. Navigate to the Project Folder

```bash
cd Public-Complaint-Portal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Navigate to the Backend Folder

```bash
cd public_complaint_portal/backend
```

### 7. Run the Application

```bash
python -m uvicorn main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🎯 Project Objectives

1. Develop a digital platform for public complaint registration.
2. Provide secure user registration and login functionality.
3. Allow citizens to submit and track complaints.
4. Implement an administrator dashboard for complaint management.
5. Enable complaint status updates.
6. Reduce manual complaint registration processes.
7. Improve transparency and communication in public grievance management.
8. Develop an organized and user-friendly web application.

## 🔮 Future Enhancements

- AI-based complaint classification.
- Automatic complaint priority detection.
- Real-time complaint status notifications.
- Email and SMS notification integration.
- Location-based complaint registration.
- Advanced complaint analytics dashboard.
- Multilingual support.
- Cloud deployment and API integration.
- Integration with government grievance management systems.

## 👨‍💻 Developer

**GOKILAMANIKANDAN P**

Computer Science and Engineering Student

**Interests:** Python Development, Web Development, Artificial Intelligence, Cloud Computing, DevOps and Software Development.

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving it a star on GitHub!

**🏛️ Public Complaint Portal – Making Public Grievance Management Smarter, Simpler and More Transparent.**
