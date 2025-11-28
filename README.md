## Backend приложение

### Стек
 - django 5
 - graphene

### Первый запуск
#### 1. Подключаем виртуальное окружение. Для этого надо в корне проекта выполнить команду

Bash:
```bash
source .venv/Scripts/activate
```
Windows:
```bash
.venv/Scripts/activate   
```

#### 2. После этого необходимо запустить миграцию. Для этого надо выполнить команду:
```bash
python manage.py migrate  
```

#### 3. После удачной миграции необходимо запустить команду для заполнения базы тестовыми данными:
```bash
python manage.py set_test_workplaces
```

#### 4. Запуск докера
```bash
docker-compose up --build
```
