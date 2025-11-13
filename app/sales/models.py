from django.db import models

PROFIT_MARGIN = 0.125;

# Create your models here.
class Sale (models.Model):
    date =  models.DateTimeField(auto_created =  True)
    sale =  models.BigIntegerField(blank= True, default=  0 )
    expenses =  models.BigIntegerField(blank= True , default=  0 )
    profit =  models.BigIntegerField(blank= True , default= 0 )
        
    def save_base(self, raw = ..., force_insert = ..., force_update = ..., using = ..., update_fields = ...):
        self.profit =  self.sale * PROFIT_MARGIN  - self.expenses;         
        return super().save_base(raw, force_insert, force_update, using, update_fields)
    

    def __str__(self):

        return str (self.date)