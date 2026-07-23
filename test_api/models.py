from django.db import models

class TestModel(models.Model):
    class_name = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    image = models.ImageField(upload_to='images/')
    id = models.AutoField(primary_key=True)
    is_active = models.BooleanField(default=True)
    is_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
