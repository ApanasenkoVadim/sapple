"""
User Management Service
Version 1.0 - Base functionality
"""

class UserManager:
    """Управление пользователями"""
    
    def __init__(self):
        self.users = {}
        self.user_counter = 0
    
    def create_user(self, name, email, department):
        """Создать нового пользователя"""
        self.user_counter += 1
        user_id = f"USER-{self.user_counter:03d}"
        
        user = {
            'id': user_id,
            'name': name,
            'email': email,
            'department': department
        }
        
        self.users[user_id] = user
        return user
    
    def get_user(self, user_id):
        """Получить информацию о пользователе"""
        return self.users.get(user_id)
    
    def list_users(self):
        """Список всех пользователей"""
        return list(self.users.values())
    
    def get_user_by_email(self, email):
        """Поиск пользователя по email"""
        for user in self.users.values():
            if user['email'] == email:
                return user
        return None
    
    def update_user(self, user_id, **kwargs):
        """Обновить данные пользователя"""
        if user_id in self.users:
            self.users[user_id].update(kwargs)
            return True
        return False


# Пример использования
if __name__ == "__main__":
    manager = UserManager()
    
    # Создание пользователей
    user1 = manager.create_user(
        "Иван Петров", 
        "ivan@company.com", 
        "IT"
    )
    user2 = manager.create_user(
        "Мария Смирнова", 
        "maria@company.com", 
        "Marketing"
    )
    
    print(f"Пользователь создан: {user1}")
    print(f"Все пользователи: {manager.list_users()}")
