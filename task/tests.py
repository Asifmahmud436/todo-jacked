from django.test import TestCase
from rest_framework.test import APIRequestFactory

factory = APIRequestFactory()

# posting tasks
request = factory.post(
    "/task/task/",
    {   
        "title": "Walk 500m",
        "description": "I wanna walk 500m this morning and let me jack up my body",
        'completed':'False',
    },
)

print(request)