from django.db import models
from Guest.models import *
from Employee.models import *
from Seller.models import tbl_Product
# Create your models here.

class tbl_request(models.Model):
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    fordate=models.DateField()
    date_date=models.DateField(auto_now_add=True)
    eservice=models.ForeignKey(tbl_eservice,on_delete=models.CASCADE) 
    request_status=models.CharField(max_length=15,default=0,null=True)

class tbl_productrequest(models.Model):
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    product=models.ForeignKey(tbl_Product,on_delete=models.CASCADE)
    requested_date=models.DateField(auto_now_add=True)
    from_date=models.DateField(null=True)
    to_date=models.DateField(null=True)
    request_amount=models.CharField(max_length=15,default=0)
    request_qty=models.CharField(max_length=80,default=1)
    request_status=models.CharField(max_length=15,default=0)
    request_noofdays=models.CharField(max_length=15,default=0)

class tbl_review(models.Model):
    user_rating=models.IntegerField(max_length=20)
    user_review=models.CharField(max_length=20)
    user_name=models.CharField(max_length=20)
    review_datetime=models.DateTimeField(auto_now_add=True)
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    product= models.ForeignKey(tbl_Product,on_delete=models.CASCADE)

class tbl_complaint(models.Model):
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    complaint_status=models.CharField(default=0,max_length=10)
    complaint_title=models.CharField(max_length=100)
    complaint_content=models.CharField(max_length=300)
    complaint_reply=models.CharField(default='Not replied',max_length=100)
    complaint_date=models.DateField(auto_now_add=True)

class tbl_feedback(models.Model):
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    feedback_content=models.CharField(max_length=300)
    feedback_date=models.DateField(auto_now_add=True)