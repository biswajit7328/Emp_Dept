from django.db import models

# Create your models here.
class Dept(models.Model):
    Dept_no=models.IntegerField(primary_key=True)
    Dept_name=models.CharField()
    Loc=models.CharField()

class Emp(models.Model):
    Dept_no=models.ForeignKey(Dept,on_delete=models.CASCADE)
    Emp_no=models.IntegerField(unique=True)
    Emp_name=models.CharField()
    Job=models.CharField()
    Mgr=models.ForeignKey('self', on_delete=models.SET_NULL,null=True)
    Hiredate=models.DateField(auto_now_add=True)
    Salary=models.DecimalField(max_digits=10,decimal_places=2)
    Commision=models.DecimalField(null=True,max_digits=10,decimal_places=2,blank=True)