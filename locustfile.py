from locust import HttpUser, task, between


class RateLimitUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task
    def hit_api(self):
        self.client.get("/check/user1")