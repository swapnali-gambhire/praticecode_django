from django.db import models

# Create your models here.
## create department model  
from django.db import models

class Department(models.Model):

    department_name = models.CharField(max_length=100)
    department_code = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.department_name



class DepartmentManager(models.Model):

    manager_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    department = models.OneToOneField(
        Department,
        on_delete=models.CASCADE,
        related_name='manager'
    )

    def __str__(self):
        return self.manager_name

