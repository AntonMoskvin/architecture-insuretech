from locust import HttpUser, task, constant
import time
import random

class IntensiveUser(HttpUser):
    wait_time = constant(0)  # БЕЗ задержек - максимальная нагрузка!

    def on_start(self):
        self.request_count = 0

    @task
    def flood_requests(self):
        self.request_count += 1

        # Случайно выбираем разные типы запросов
        if random.random() < 0.3:  # 30% запросов с параметрами
            self.client.get(f"/?cache={random.randint(1, 1000)}")
        elif random.random() < 0.1:  # 10% запросов к несуществующим путям
            self.client.get(f"/api/v{random.randint(1, 3)}/data")
        else:  # 60% обычных запросов
            self.client.get("/")

        # Каждые 100 запросов делаем "тяжёлый" запрос
        if self.request_count % 100 == 0:
            time.sleep(0.5)  # Задержка для имитации тяжёлого запроса
            self.client.get("/")