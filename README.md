# Sapple - Apple Devices Management System

## Описание проекта
Sapple — это система управления устройствами Apple для корпоративной среды. Она предназначена для учета, мониторинга и управления всеми MacBook, iPhone и iPad в компании.

## Цель системы
Упростить администрирование корпоративного парка устройств Apple через централизованный сервис с функциями мониторинга, безопасности и аналитики.

## Основные функции
- 📱 **Учет устройств** — регистрация и каталогизация всех Apple устройств
- 👥 **Управление пользователями** — привязка устройств к сотрудникам
- 📊 **Мониторинг** — отслеживание статуса и производительности устройств
- 🔔 **Уведомления** — оповещение о проблемах и критических событиях
- 🤖 **AI Аналитика** — анализ паттернов использования и прогнозирование проблем

## Архитектура системы

### Модульная архитектура
```
User Interface (Web/API)
       ↓
API Gateway (services/api.py)
       ↓
Микросервисы:
  - Device Management (backend/device_management.py)
  - User Management (backend/user_management.py)
  - Monitoring (backend/monitoring.py)
  - Notifications (backend/notifications.py)
  - Analytics (backend/analytics.py)
```

### Компоненты
- **backend/** — основные сервисы
  - `device_management.py` — учет устройств
  - `user_management.py` — управление пользователями
  - `monitoring.py` — мониторинг устройств (v2+)
  - `notifications.py` — система уведомлений (v2+)
  - `analytics.py` — AI аналитика (v2+)
  
- **services/** — API слой
  - `api.py` — REST API для взаимодействия с клиентами

- **docs/** — документация
  - `ARCHITECTURE.md` — детальное описание архитектуры

## Инструкции по запуску

### Требования
- Python 3.8+
- Git

### Установка и запуск
```bash
# Клонирование репозитория
git clone https://github.com/username/sapple.git
cd sapple

# Установка зависимостей (когда будут добавлены)
pip install -r requirements.txt

# Запуск API сервера
python services/api.py

# REST API будет доступна на http://localhost:5000
```

## Версии проекта

### Version 1.0
- Базовое управление устройствами
- Управление пользователями
- Простой API

### Version 2.0
- + Система мониторинга
- + Push уведомления
- + AI аналитика

## Лицензия
MIT

## Контакты
Автор: Студент
Email: student@company.com
