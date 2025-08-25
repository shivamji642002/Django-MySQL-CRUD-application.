# 📚 Django + MySQL CRUD Application

A simple **Django CRUD (Create, Read, Update, Delete)** project using **MySQL** as the database and **Bootstrap 5** for frontend styling.

---

## 🚀 Features
- Add new students
- View all students in a table
- Update student details
- Delete students with confirmation
- Beautiful Bootstrap design

---

## 📂 Project Structure
```
django-crud-mysql/
│── manage.py
│── requirements.txt
│── myproject/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
│── students/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   └── students/
│   │       ├── student_list.html
│   │       └── student_update.html
```
---

## ⚙️ Setup Instructions

### 1️⃣ Clone repository
```bash
git clone https://github.com/your-username/django-crud-mysql.git
cd django-crud-mysql
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate # On Mac/Linux
```

### 3️⃣ Install Requirements
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Database
- Open **myproject/settings.py**
- Update `DATABASES` section with your MySQL username & password

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'crud_db',
        'USER': 'root',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

- Create the database in MySQL:
```sql
CREATE DATABASE crud_db;
```

### 5️⃣ Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6️⃣ Start Server
```bash
python manage.py runserver
```

Visit 👉 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🛠 Screenshots (Optional)
- Student list page with add form
- Update student page

---

## 📦 Requirements
- Django 5+
- mysqlclient (or pymysql)

---

## 🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first.

---

## 📜 License
MIT License
