"""
Notifications Service
Version 2.0 - Added notifications functionality
"""

from datetime import datetime

class NotificationService:
    """Система уведомлений"""
    
    def __init__(self):
        self.notifications = []
        self.subscriptions = {}  # user_id -> [channels]
    
    def subscribe_user(self, user_id, channels):
        """Подписать пользователя на уведомления"""
        # channels: ['email', 'push', 'sms']
        self.subscriptions[user_id] = channels
        return {'user_id': user_id, 'channels': channels}
    
    def send_notification(self, user_id, title, message, notification_type):
        """Отправить уведомление"""
        notification = {
            'user_id': user_id,
            'title': title,
            'message': message,
            'type': notification_type,  # 'alert', 'info', 'warning'
            'timestamp': datetime.now().isoformat(),
            'read': False
        }
        
        self.notifications.append(notification)
        
        # Отправка через подписанные каналы
        channels = self.subscriptions.get(user_id, ['email'])
        return {
            'notification': notification,
            'sent_via': channels
        }
    
    def get_user_notifications(self, user_id):
        """Получить уведомления пользователя"""
        return [n for n in self.notifications if n['user_id'] == user_id]
    
    def get_unread_count(self, user_id):
        """Количество непрочитанных уведомлений"""
        notifications = self.get_user_notifications(user_id)
        return len([n for n in notifications if not n['read']])
    
    def mark_as_read(self, notification_index):
        """Отметить уведомление как прочитанное"""
        if notification_index < len(self.notifications):
            self.notifications[notification_index]['read'] = True
            return True
        return False


# Пример использования
if __name__ == "__main__":
    notify = NotificationService()
    
    # Подписка пользователя
    notify.subscribe_user("USER-001", ['email', 'push'])
    
    # Отправка уведомления
    result = notify.send_notification(
        "USER-001",
        "Low Battery Alert",
        "Your MacBook battery is at 15%",
        "alert"
    )
    print(f"Уведомление отправлено: {result}")
    
    # Получение уведомлений
    notifications = notify.get_user_notifications("USER-001")
    print(f"Уведомлений: {len(notifications)}")
