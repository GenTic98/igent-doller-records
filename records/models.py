
from django.db import models
class Transaction(models.Model):
    CATEGORY_CHOICES=[('Household','Household'),('Trading','Trading'),('Gaming','Gaming'),('Others','Others')]
    TYPE_CHOICES=[('Credit','Credit'),('Debit','Debit')]
    category=models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    tx_type=models.CharField(max_length=10,choices=TYPE_CHOICES)
    description=models.CharField(max_length=255)
    amount=models.DecimalField(max_digits=12,decimal_places=2)
    tx_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-tx_date','-id']
