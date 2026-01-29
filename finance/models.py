from django.db import models

class PaymentMethod(models.Model):
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE)
    method = models.CharField(max_length=50)  # e.g. mobile_money, bank, voucher, cash
    details = models.JSONField(default=dict, blank=True)

class FeeBill(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField(null=True, blank=True)
    arrears = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

class Payment(models.Model):
    bill = models.ForeignKey('finance.FeeBill', on_delete=models.CASCADE)
    method = models.ForeignKey('finance.PaymentMethod', null=True, blank=True, on_delete=models.SET_NULL)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)
    receipt_reference = models.CharField(max_length=128, null=True, blank=True)
