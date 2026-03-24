"""
Device Monitoring Service
Version 2.0 - Added monitoring functionality
"""

from datetime import datetime

class MonitoringService:
    """Мониторинг состояния и производительности устройств"""
    
    def __init__(self):
        self.metrics = {}  # device_id -> metrics
        self.alerts = []
    
    def collect_metrics(self, device_id, battery_level, cpu_usage, memory_usage):
        """Сбор метрик устройства"""
        metric = {
            'device_id': device_id,
            'battery_level': battery_level,
            'cpu_usage': cpu_usage,
            'memory_usage': memory_usage,
            'timestamp': datetime.now().isoformat()
        }
        
        if device_id not in self.metrics:
            self.metrics[device_id] = []
        
        self.metrics[device_id].append(metric)
        
        # Проверка критических состояний
        if battery_level < 20:
            self.create_alert(device_id, "LOW_BATTERY", 
                             f"Battery low: {battery_level}%")
        if cpu_usage > 95:
            self.create_alert(device_id, "HIGH_CPU", 
                             f"CPU usage: {cpu_usage}%")
        
        return metric
    
    def get_device_metrics(self, device_id):
        """Получить все метрики устройства"""
        return self.metrics.get(device_id, [])
    
    def get_latest_metric(self, device_id):
        """Получить последнюю метрику"""
        metrics = self.metrics.get(device_id, [])
        return metrics[-1] if metrics else None
    
    def create_alert(self, device_id, alert_type, message):
        """Создать алерт"""
        alert = {
            'device_id': device_id,
            'type': alert_type,
            'message': message,
            'timestamp': datetime.now().isoformat(),
            'read': False
        }
        self.alerts.append(alert)
        return alert
    
    def get_active_alerts(self):
        """Получить активные алерты"""
        return [a for a in self.alerts if not a['read']]
    
    def health_check(self, device_id):
        """Проверка здоровья устройства"""
        latest = self.get_latest_metric(device_id)
        if not latest:
            return 'UNKNOWN'
        
        if latest['battery_level'] < 20 or latest['cpu_usage'] > 95:
            return 'CRITICAL'
        elif latest['battery_level'] < 40 or latest['cpu_usage'] > 80:
            return 'WARNING'
        else:
            return 'HEALTHY'


# Пример использования
if __name__ == "__main__":
    monitor = MonitoringService()
    
    # Сбор метрик
    metric = monitor.collect_metrics("DEV-0001", battery_level=85, 
                                     cpu_usage=45, memory_usage=60)
    print(f"Метрика собрана: {metric}")
    
    # Проверка здоровья
    health = monitor.health_check("DEV-0001")
    print(f"Статус устройства: {health}")
