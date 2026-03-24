"""
REST API for Sapple
Version 2.0 - Extended with monitoring, notifications and analytics
"""

from backend.device_management import DeviceManager
from backend.user_management import UserManager
from backend.monitoring import MonitoringService
from backend.notifications import NotificationService
from backend.analytics import AnalyticsService

class SappleAPI:
    """API для взаимодействия с системой"""
    
    def __init__(self):
        self.device_manager = DeviceManager()
        self.user_manager = UserManager()
        self.monitoring = MonitoringService()
        self.notifications = NotificationService()
        self.analytics = AnalyticsService()
    
    def register_device(self, name, device_type, serial_number, user_id):
        """POST /devices - Регистрация устройства"""
        return self.device_manager.register_device(
            name, device_type, serial_number, user_id
        )
    
    def get_devices(self):
        """GET /devices - Получить все устройства"""
        return self.device_manager.list_devices()
    
    def create_user(self, name, email, department):
        """POST /users - Создать пользователя"""
        return self.user_manager.create_user(name, email, department)
    
    def get_users(self):
        """GET /users - Получить всех пользователей"""
        return self.user_manager.list_users()
    
    def get_user_devices(self, user_id):
        """GET /users/{user_id}/devices - Устройства пользователя"""
        return self.device_manager.get_user_devices(user_id)
    
    # V2.0 - Monitoring endpoints
    def collect_device_metrics(self, device_id, battery, cpu, memory):
        """POST /devices/{device_id}/metrics - Сбор метрик"""
        return self.monitoring.collect_metrics(device_id, battery, cpu, memory)
    
    def get_device_health(self, device_id):
        """GET /devices/{device_id}/health - Статус здоровья устройства"""
        return self.monitoring.health_check(device_id)
    
    def get_active_alerts(self):
        """GET /alerts - Активные алерты"""
        return self.monitoring.get_active_alerts()
    
    # V2.0 - Notifications endpoints
    def send_notification(self, user_id, title, message, notif_type):
        """POST /notifications - Отправить уведомление"""
        return self.notifications.send_notification(user_id, title, message, notif_type)
    
    def get_user_notifications(self, user_id):
        """GET /notifications?user_id={user_id} - Уведомления пользователя"""
        return self.notifications.get_user_notifications(user_id)
    
    # V2.0 - Analytics endpoints
    def generate_device_report(self, device_id):
        """GET /devices/{device_id}/report - Аналитический отчет"""
        metrics = self.monitoring.get_device_metrics(device_id)
        return self.analytics.generate_report(device_id, metrics)
    
    def get_device_predictions(self, device_id):
        """GET /devices/{device_id}/predictions - Предсказания проблем"""
        metrics = self.monitoring.get_device_metrics(device_id)
        return self.analytics.predict_issues(device_id, metrics)


# Пример использования
if __name__ == "__main__":
    api = SappleAPI()
    
    # V1.0 - Создание пользователей и устройств
    user = api.create_user("Иван Петров", "ivan@company.com", "IT")
    print(f"Пользователь: {user}")
    
    device = api.register_device(
        "MacBook Pro 14", 
        "MacBook", 
        "SN123456", 
        user['id']
    )
    print(f"Устройство: {device}")
    
    # V2.0 - Сбор метрик и мониторинг
    metric = api.collect_device_metrics(device['id'], battery=85, cpu=45, memory=60)
    print(f"Метрика: {metric}")
    
    health = api.get_device_health(device['id'])
    print(f"Статус здоровья: {health}")
    
    # V2.0 - Уведомления
    api.notifications.subscribe_user(user['id'], ['email', 'push'])
    notif = api.send_notification(user['id'], "Device Alert", "Your MacBook battery is low", "alert")
    print(f"Уведомление: {notif}")
    
    # V2.0 - Аналитика
    report = api.generate_device_report(device['id'])
    print(f"Отчет: {report}")

