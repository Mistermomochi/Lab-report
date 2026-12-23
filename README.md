# ТехноДом — интернет-магазин бытовой техники

Учебный веб-проект (курсовая работа). Интернет-магазин для розничной
торговли бытовой техникой: каталог с фильтрацией и поиском, корзина на
сессиях, оформление заказа с имитацией оплаты и панель администратора
со сводной статистикой продаж.

**Стек:** Python 3.13 · Django 6.1 · SQLite · HTML/CSS · Bootstrap 5

---

## Возможности

**Покупатель:**
- Просмотр каталога с пагинацией по 12 карточек
- Поиск по названию, фильтр по категории и ценовому диапазону, сортировка
- Карточка товара с описанием, ценой, наличием и фото
- Корзина: добавление, изменение количества, удаление позиции, расчёт итога
- Оформление заказа (только для зарегистрированных) и имитация оплаты
- Страница «Мои заказы» с текущим статусом

**Администратор:**
- Ведение категорий и товаров (редактирование цены/остатка прямо из списка)
- Обработка заказов: смена статуса, просмотр позиций
- Сводная статистика: заказы по статусам, выручка за день, число товаров в продаже

---

## Структура проекта

```text
C:\Users\User\Desktop\shop\config                                   
C:\Users\User\Desktop\shop\shop                                     
C:\Users\User\Desktop\shop\db.sqlite3                               
C:\Users\User\Desktop\shop\manage.py                                
C:\Users\User\Desktop\shop\my_project.zip                           
C:\Users\User\Desktop\shop\README.md                                
C:\Users\User\Desktop\shop\requirements.txt                         
C:\Users\User\Desktop\shop\tree.txt                                 
C:\Users\User\Desktop\shop\config\asgi.py                           
C:\Users\User\Desktop\shop\config\settings.py                       
C:\Users\User\Desktop\shop\config\urls.py                           
C:\Users\User\Desktop\shop\config\wsgi.py                           
C:\Users\User\Desktop\shop\config\__init__.py                       
C:\Users\User\Desktop\shop\shop\management                          
C:\Users\User\Desktop\shop\shop\migrations                          
C:\Users\User\Desktop\shop\shop\static                              
C:\Users\User\Desktop\shop\shop\templates                           
C:\Users\User\Desktop\shop\shop\admin.py                            
C:\Users\User\Desktop\shop\shop\apps.py                             
C:\Users\User\Desktop\shop\shop\cart.py                             
C:\Users\User\Desktop\shop\shop\context_processors.py               
C:\Users\User\Desktop\shop\shop\forms.py                            
C:\Users\User\Desktop\shop\shop\models.py                           
C:\Users\User\Desktop\shop\shop\tests.py                            
C:\Users\User\Desktop\shop\shop\urls.py                             
C:\Users\User\Desktop\shop\shop\views.py                            
C:\Users\User\Desktop\shop\shop\__init__.py                         
C:\Users\User\Desktop\shop\shop\management\commands                 
C:\Users\User\Desktop\shop\shop\management\__init__.py              
C:\Users\User\Desktop\shop\shop\management\commands\seed_catalog.py 
C:\Users\User\Desktop\shop\shop\management\commands\__init__.py     
C:\Users\User\Desktop\shop\shop\migrations\0001_initial.py          
C:\Users\User\Desktop\shop\shop\migrations\__init__.py              
C:\Users\User\Desktop\shop\shop\static\css                          
C:\Users\User\Desktop\shop\shop\static\css\style.css                
C:\Users\User\Desktop\shop\shop\templates\admin                     
C:\Users\User\Desktop\shop\shop\templates\shop                      
C:\Users\User\Desktop\shop\shop\templates\admin\technodom_index.html
C:\Users\User\Desktop\shop\shop\templates\shop\base.html            
C:\Users\User\Desktop\shop\shop\templates\shop\cart.html            
C:\Users\User\Desktop\shop\shop\templates\shop\catalog.html         
C:\Users\User\Desktop\shop\shop\templates\shop\checkout.html        
C:\Users\User\Desktop\shop\shop\templates\shop\home.html            
C:\Users\User\Desktop\shop\shop\templates\shop\login.html           
C:\Users\User\Desktop\shop\shop\templates\shop\orders.html          
C:\Users\User\Desktop\shop\shop\templates\shop\order_detail.html    
C:\Users\User\Desktop\shop\shop\templates\shop\pay.html             
C:\Users\User\Desktop\shop\shop\templates\shop\product.html         
C:\Users\User\Desktop\shop\shop\templates\shop\register.html        
C:\Users\User\Desktop\shop\shop\templates\shop\_product_card.html   


## Установка и запуск

```bash
# 1. Клонировать и перейти в папку
git clone https://github.com/Mistermomochi/Lab-report.git
cd Lab-report

# 2. Создать и активировать виртуальное окружение
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Применить миграции (создать таблицы)
python manage.py migrate

# 5. Создать учётную запись администратора
python manage.py createsuperuser

# 6. Наполнить каталог тестовыми товарами
python manage.py seed_catalog

# 7. Запустить сервер разработки
python manage.py runserver

Сайт: http://127.0.0.1:8000/
Админка: http://127.0.0.1:8000/admin/
Команда seed_catalog идемпотентна (get_or_create): повторный запуск
не создаёт дубликатов. Для чистого демо-состояния сначала удалите
db.sqlite3 и выполните migrate заново.