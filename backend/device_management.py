"""
Device Management Service
Version 1.0 - Base functionality
"""

class DeviceManager:
    """Управление устройствами Apple"""
    
    def __init__(self):
        self.devices = {}
        self.device_counter = 0
    
    def register_device(self, name, device_type, serial_number, owner_id):
        """Регистрация нового устройства"""
        self.device_counter += 1
        device_id = f"DEV-{self.device_counter:04d}"
        
        device = {
            'id': device_id,
            'name': name,
            'type': device_type,  # MacBook, iPhone, iPad
            'serial_number': serial_number,
            'owner_id': owner_id,
            'status': 'active'
        }
        
        self.devices[device_id] = device
        return device
    
    def get_device(self, device_id):
        """Получить информацию о устройстве"""
        return self.devices.get(device_id)
    
    def list_devices(self):
        """Список всех устройств"""
        return list(self.devices.values())
    
    def update_device_status(self, device_id, status):
        """Обновить статус устройства"""
        if device_id in self.devices:
            self.devices[device_id]['status'] = status
            return True
        return False
    
    def get_user_devices(self, owner_id):
        """Получить все устройства пользователя"""
        return [d for d in self.devices.values() if d['owner_id'] == owner_id]


# Пример использования
if __name__ == "__main__":
    manager = DeviceManager()
    
    # Регистрация устройств
    device1 = manager.register_device(
        "MacBook Pro 14", 
        "MacBook", 
        "SN123456", 
        "USER-001"
    )
    print(f"Зарегистрировано: {device1}")
    
    # Список устройств
    print(f"Все устройства: {manager.list_devices()}")
