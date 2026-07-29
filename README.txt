# POSTMAN HAVOLASI

**Postman Documentation:**
https://documenter.getpostman.com/view/56480938/2sBY4SMeWXd3

#imtihon loyihasi – Django REST Framework API

Ushbu loyiha **Django REST Framework (DRF)** asosida yaratilgan backend API hisoblanadi. Loyiha ijtimoiy tarmoq (social platforma) uslubida ishlab chiqilgan bo'lib, foydalanuvchilarni ro'yxatdan o'tkazish, autentifikatsiya qilish, postlar yaratish, izohlash, layk bosish, kuzatish (follow) va qidiruv kabi imkoniyatlarni o'z ichiga oladi.

## Loyiha imkoniyatlari

* Foydalanuvchini ro'yxatdan o'tkazish (Sign Up)
* Tizimga kirish (Login)
* Tizimdan chiqish (Logout)
* JWT Authentication
* Foydalanuvchi profilini ko'rish va tahrirlash
* Boshqa foydalanuvchilarni Follow / Unfollow qilish
* Post yaratish
* Postlarni ko'rish
* Postni tahrirlash
* Postni o'chirish
* Postga Like / Unlike bosish
* Postlarga izoh (Comment) yozish
* Izohlarni tahrirlash va o'chirish
* Postlarni qidirish (Search)
* Postlarni filterlash (Category, Author va Ordering bo'yicha)
* Rasm (Media) yuklash
* Swagger va ReDoc API hujjatlari

---

## Ishlatilgan texnologiyalar

* Python
* Django
* Django REST Framework
* Simple JWT
* drf-spectacular
* Pillow

---

## Loyiha tuzilishi

### users/

Foydalanuvchi autentifikatsiyasi, profil va Follow tizimi.

### posts/

Postlar, izohlar (comments), layklar va kategoriyalar.

### baseapp/

Swagger, ReDoc va API hujjatlari.

### core/

Asosiy loyiha konfiguratsiyasi va URL sozlamalari.

---

## Loyihani ishga tushirish

### 1. Loyiha papkasiga kiring

```bash
cd Exam_project
```

### 2. Virtual muhit yarating va faollashtiring

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Kerakli kutubxonalarni o'rnating

```bash
pip install django djangorestframework djangorestframework-simplejwt drf-spectacular drf-spectacular-sidecar Pillow
```

### 4. Migratsiyalarni bajaring

```bash
python manage.py migrate
```

### 5. Superuser yarating (ixtiyoriy)

```bash
python manage.py createsuperuser
```

### 6. Serverni ishga tushiring

```bash
python manage.py runserver
```

---

# API Endpointlari

## Foydalanuvchi (Users)

| Method | Endpoint                    | Tavsif                                  |
| ------ | --------------------------- | --------------------------------------- |
| POST   | `/users/signup`             | Ro'yxatdan o'tish                       |
| POST   | `/users/login`              | Tizimga kirish                          |
| GET    | `/users/profile`            | Profilni ko'rish                        |
| PATCH  | `/users/profile`            | Profilni yangilash                      |
| POST   | `/users/logout`             | Tizimdan chiqish                        |
| POST   | `/users/token_refresh`      | JWT tokenni yangilash                   |
| POST   | `/users/follow_toggle/<id>` | Follow / Unfollow                       |
| GET    | `/users/follow_list/<id>`   | Follow qilgan foydalanuvchilar ro'yxati |

---

## Postlar (Posts)

| Method | Endpoint                            | Tavsif                 |
| ------ | ----------------------------------- | ---------------------- |
| POST   | `/posts/create_list`                | Post yaratish          |
| GET    | `/posts/create_list`                | Barcha postlarni olish |
| GET    | `/posts/update_delete_detail/<id>`  | Bitta postni ko'rish   |
| PATCH  | `/posts/update_delete_detail/<id>`  | Postni tahrirlash      |
| DELETE | `/posts/update_delete_detail/<id>`  | Postni o'chirish       |
| POST   | `/posts/like_dislike/<id>`          | Like / Unlike          |
| POST   | `/posts/comment_post_list/<id>`     | Izoh qo'shish          |
| GET    | `/posts/comment_post_list/<id>`     | Izohlarni olish        |
| PATCH  | `/posts/comment_delete_update/<id>` | Izohni tahrirlash      |
| DELETE | `/posts/comment_delete_update/<id>` | Izohni o'chirish       |
| GET    | `/posts/search`                     | Postlarni qidirish     |
| GET    | `/posts/filter`                     | Postlarni filterlash   |

---

# API Hujjatlari

* **Swagger UI:** `/api/docs/swagger/`
* **ReDoc:** `/api/docs/redoc/`
* **OpenAPI Schema:** `/api/schema/`

---

# Qo'shimcha ma'lumot

* Himoyalangan endpointlar uchun **JWT Authentication** ishlatiladi.
* Yuklangan media fayllar `media/` papkasida saqlanadi.
* Loyiha hozirda **SQLite** ma'lumotlar bazasi bilan ishlab chiqilgan.
* API bilan ishlash uchun yuqoridagi **Postman Documentation** havolasidan foydalanishingiz mumkin.
