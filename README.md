# Student Management System

> A Python desktop application for managing student records, connecting to MySQL, and visualizing academic performance through an interactive Tkinter interface.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/UI-Tkinter-0F766E)](https://docs.python.org/3/library/tkinter.html)
[![MySQL](https://img.shields.io/badge/Database-MySQL-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Matplotlib](https://img.shields.io/badge/Charts-Matplotlib-11557C)](https://matplotlib.org/)

## Overview

Student Management System demonstrates practical desktop software development with Python. It combines a graphical user interface, database-backed CRUD workflows, authentication screens, student records, notes, and performance visualizations.

## Key features

- Login and application access flow
- Add, update, delete, search, and view student records
- MySQL database connectivity
- Student performance management
- Bar, pie, and line chart visualizations
- Notes and text-editor functionality
- Desktop interface built with Tkinter

## Screenshots

### Login screen

![Login screen](student/login.png)

### Dashboard

![Dashboard](student/dashboard.png)

### Student records

![Student records](student/records.png)

### Performance visualization

![Performance graph](student/performance-graph.png)

## Tech stack

- Python
- Tkinter
- MySQL and `mysql-connector-python`
- Matplotlib
- Pillow
- `python-dotenv`
- Emoji support through the `emoji` package

## Run locally

```bash
git clone https://github.com/gopika-13-S/Student-management-system.git
cd Student-management-system
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install pillow python-dotenv emoji matplotlib mysql-connector-python
```

Before launching the application, configure a local MySQL database and store connection values in a `.env` file. Never commit real passwords or credentials to GitHub.

The main application file is:

```text
Student management/Student management.py
```

Run it with:

```bash
python "Student management/Student management.py"
```

## Project structure

```text
Student-management-system/
├── Student management/
│   ├── Student management.py
│   ├── design.jpg
│   └── pgeps.jpeg
├── student/
│   ├── dashboard.png
│   ├── login.png
│   ├── performance-graph.png
│   └── records.png
└── README.md
```

## Scope

This project is an educational desktop application. Before production use, authentication, database credentials, validation, permissions, backups, and sensitive student data handling would need stronger security controls.

## Author

**Gopika S** · [GitHub](https://github.com/gopika-13-S) · [LinkedIn](https://www.linkedin.com/in/gopika-s-105247305)
