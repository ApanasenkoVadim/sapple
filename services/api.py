"""
Simple REST API for Sapple
Version 1.0 - Base endpoints
"""

from backend.device_management import DeviceManager
from backend.user_management import UserManager

class SappleAPI:
    """API для взаимодействия с системой"""
    
    def __init__(self):
        self.device_manager = DeviceManager()
        self.user_manager = UserManager()
    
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


# Пример использования
if __name__ == "__main__":
    api = SappleAPI()
    
    # Создание пользователей
    user = api.create_user("Иван Петров", "ivan@company.com", "IT")
    print(f"Пользователь: {user}")
    
    # Регистрация устройства
    device = api.register_device(
        "MacBook Pro 14", 
        "MacBook", 
        "SN123456", 
        user['id']
    )
    print(f"Устройство: {device}")
    
    # Получение всех устройств
    all_devices = api.get_devices()
    print(f"Всего устройств: {len(all_devices)}")
