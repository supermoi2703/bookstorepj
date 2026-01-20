# 📚 BookStorePJ  
**Môn:** Kiến trúc và Thiết kế Phần mềm  
**Công nghệ:** Python 3.11, Django, MySQL  

Dự án được triển khai theo 3 kiến trúc phần mềm:

- 🅰️ Monolithic Django  
- 🅱️ Clean Architecture (Django + Domain Layer)  
- 🅾️ Microservices (Multiple Django Services)  

---

## 🔧 YÊU CẦU MÔI TRƯỜNG CHUNG

- Python >= 3.10 (khuyến nghị 3.11.4 trở lên)  
- MySQL Server  
- pip, virtualenv  
- VS Code  

---

## 🅰️ A. CHẠY DỰ ÁN THEO KIẾN TRÚC MONOLITHIC  

### 📁 Cấu trúc thư mục

```
bookstore_mono/
├── manage.py
├── bookstore/
├── accounts/
├── books/
└── cart/


---

### 1️⃣ Tạo và kích hoạt môi trường ảo

```bash
python -m venv venv
venv\Scripts\activate

2️⃣ Cài đặt thư viện
pip install django mysqlclient

3️⃣ Cấu hình database MySQL

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bookstore_mono',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

4️⃣ Tạo database trong MySQL

CREATE DATABASE bookstore_mono CHARACTER SET utf8mb4;

5️⃣ Migrate & chạy server

python manage.py makemigrations

python manage.py migrate

python manage.py createsuperuser
python manage.py runserver

Trang chính: http://127.0.0.1:8000

🅱️B. CHẠY DỰ ÁN THEO KIẾN TRÚC CLEAN ARCHITECTURE
Cấu trúc thư mục
bookstore_clean/
 ├── manage.py
 ├── framework/        (Django apps: accounts, books, cart)
 ├── domain/           (entities, repositories)
 ├── usecases/
 ├── infrastructure/
 └── interfaces/

1️⃣ Kích hoạt venv & cài thư viện
venv\Scripts\activate
pip install django mysqlclient

2️⃣ Cấu hình database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bookstore_clean',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

3️⃣ Tạo database
CREATE DATABASE bookstore_clean CHARACTER SET utf8mb4;

4️⃣ Migrate & chạy
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

5️⃣ Truy cập
Web: http://127.0.0.1:8000

🅾️ C. CHẠY DỰ ÁN THEO KIẾN TRÚC MICROSERVICES
Dự án chia thành 3 service độc lập:
🔹 account_service
🔹 book_service
🔹 cart_service

Mỗi service là một Django project riêng và chạy ở port khác nhau.

🔹 1. Account Service
cd account_service
venv\Scripts\activate
pip install django mysqlclient

Database:
CREATE DATABASE account_service;

python manage.py migrate
python manage.py runserver 8001
👉 http://127.0.0.1:8001

🔹 2. Book Service
cd book_service
venv\Scripts\activate
pip install django mysqlclient

Database:
CREATE DATABASE book_service;

python manage.py migrate
python manage.py runserver 8002
👉 http://127.0.0.1:8002

🔹 3. Cart Service
cd cart_service
venv\Scripts\activate
pip install django mysqlclient
Database:

CREATE DATABASE cart_service;

python manage.py migrate
python manage.py runserver 8003
👉 http://127.0.0.1:8003