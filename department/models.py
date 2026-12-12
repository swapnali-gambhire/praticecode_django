from django.db import models

# Create your models here.
## create department model 

### django one to one 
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
    
###### one to many ##########

class DepartmentEmployee(models.Model):

    employee_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    def __str__(self):
        return self.employee_name
    
# ### many to many #########3

class Project(models.Model):

    project_name = models.CharField(max_length=100)
    project_description = models.TextField()

    departments = models.ManyToManyField(
        Department,
        related_name='projects'
    )

    def __str__(self):
        return self.project_name



