# Архитектура системы Sapple

## Обзор
Sapple использует микросервисную архитектуру для масштабируемости и модульности.

## Слои приложения

### 1. API Layer (services/)
- Основной входной точкой является REST API (`api.py`)
- Обрабатывает HTTP запросы от клиентов
- Маршрутизирует запросы в соответствующие сервисы

### 2. Business Logic Layer (backend/)

#### Device Management (`device_management.py`)
- Регистрация новых устройств
- Обновление информации о устройствах
- Удаление устройств
- Поиск по параметрам

#### User Management (`user_management.py`)
- Управление пользователями компании
- Привязка устройств к пользователям
- Управление правами доступа

#### Monitoring (`monitoring.py`) — **V2+**
- Сбор метрик производительности
- Проверка состояния батареи
- Обнаружение проблем

#### Notifications (`notifications.py`) — **V2+**
- Отправка уведомлений пользователям
- Поддержка email и push-уведомлений
- Управление очередью сообщений

#### Analytics (`analytics.py`) — **V2+**
- Анализ паттернов использования
- AI прогнозирование проблем
- Отчеты для руководства

## Модель данных (уровень V1)

```json
Device:
{
  "id": "string",
  "name": "string",
  "type": "MacBook|iPhone|iPad",
  "serial_number": "string",
  "owner_id": "string",
  "status": "active|inactive",
  "created_at": "datetime"
}

User:
{
  "id": "string",
  "name": "string",
  "email": "string",
  "department": "string"
}
```

## Развертывание
- Текущая версия: локальное развертывание
- Production: требует Docker и Nginx

## Масштабирование (Future)
- Redis для кеширования
- PostgreSQL вместо памяти
- Kubernetes для оркестрации
