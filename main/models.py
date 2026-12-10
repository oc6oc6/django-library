from django.db import models

class Application(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'Новая'
        IN_PROGRESS = 'in_progress', 'Идет обучение'
        COMPLETED = 'completed', 'Обучение завершено'

    user_name = models.CharField(max_length=100)
    course = models.CharField(max_length=200)
    start_date = models.DateField()
    payment = models.CharField(max_length=20)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.course} - {self.user_name}'
