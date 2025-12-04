from locust import HttpUser, task, between
import time

class MemoryUser(HttpUser):
    wait_time = between(0.05, 0.1)  # Частые запросы

    @task(3)
    def fast_request(self):
        # Быстрые запросы
        self.client.get("/")

    @task(1)
    def slow_request(self):
        # Медленные запросы для имитации нагрузки
        time.sleep(0.3)
        self.client.get("/")