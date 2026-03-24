"""
AI Analytics Service
Version 2.0 - Added analytics functionality
"""

from datetime import datetime

class AnalyticsService:
    """AI аналитика и предсказания"""
    
    def __init__(self):
        self.device_history = {}
        self.predictions = {}
    
    def analyze_device_usage(self, device_id, metrics_list):
        """Анализ паттернов использования устройства"""
        if not metrics_list or len(metrics_list) < 2:
            return {'status': 'insufficient_data'}
        
        # Простой анализ
        avg_battery = sum(m['battery_level'] for m in metrics_list) / len(metrics_list)
        avg_cpu = sum(m['cpu_usage'] for m in metrics_list) / len(metrics_list)
        
        analysis = {
            'device_id': device_id,
            'metrics_analyzed': len(metrics_list),
            'avg_battery': round(avg_battery, 2),
            'avg_cpu': round(avg_cpu, 2),
            'usage_pattern': self._classify_usage(avg_cpu),
            'timestamp': datetime.now().isoformat()
        }
        
        return analysis
    
    def predict_issues(self, device_id, metrics_list):
        """Предсказание проблем на основе AI"""
        if not metrics_list:
            return []
        
        latest = metrics_list[-1]
        predictions = []
        
        # Прогнозирование проблем
        if latest['battery_level'] < 30:
            predictions.append({
                'issue': 'battery_drain_soon',
                'severity': 'medium',
                'message': 'Батарея разрядится в течение 2-3 часов',
                'recommended_action': 'Зарядить устройство'
            })
        
        if latest['cpu_usage'] > 90 and latest['memory_usage'] > 85:
            predictions.append({
                'issue': 'performance_degradation',
                'severity': 'high',
                'message': 'Устройство может замедлиться',
                'recommended_action': 'Закрыть лишние приложения'
            })
        
        self.predictions[device_id] = predictions
        return predictions
    
    def _classify_usage(self, avg_cpu):
        """Классификация паттерна использования"""
        if avg_cpu < 30:
            return 'light'
        elif avg_cpu < 70:
            return 'moderate'
        else:
            return 'heavy'
    
    def generate_report(self, device_id, metrics_list):
        """Генерация аналитического отчета"""
        analysis = self.analyze_device_usage(device_id, metrics_list)
        predictions = self.predict_issues(device_id, metrics_list)
        
        report = {
            'device_id': device_id,
            'analysis': analysis,
            'predictions': predictions,
            'report_date': datetime.now().isoformat()
        }
        
        return report


# Пример использования
if __name__ == "__main__":
    analytics = AnalyticsService()
    
    # Симуляция метрик
    metrics = [
        {'battery_level': 100, 'cpu_usage': 20, 'memory_usage': 40},
        {'battery_level': 95, 'cpu_usage': 35, 'memory_usage': 50},
        {'battery_level': 85, 'cpu_usage': 45, 'memory_usage': 60},
    ]
    
    # Анализ
    report = analytics.generate_report("DEV-0001", metrics)
    print(f"Отчет: {report}")
