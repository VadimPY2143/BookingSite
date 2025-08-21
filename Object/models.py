from django.db import models
from Accounts.models import CreateUser
from base import TimeStamp


class CreateObject(TimeStamp):
    OBJECT_CHOICES = [
        ('HOTEL', 'hotel'),
        ('APARTMENTS', 'apartments'),
        ('HOUSE', 'house'),
        ('VILLA', 'villa'),
        ('MOTEL', 'motel')
    ]
    name = models.CharField(max_length=100, null=False, db_index=True)
    description = models.TextField(blank=True, null=True)
    settlement_type = models.CharField(max_length=10, choices=OBJECT_CHOICES, default='HOTEL', null=False)
    price = models.PositiveIntegerField(null=False)
    image = models.CharField(max_length=255, null=False)
    avg_rating = models.PositiveIntegerField(null=False, default=0)


class Review(TimeStamp):
    object_name = models.ForeignKey(CreateObject, on_delete=models.CASCADE)
    user = models.ForeignKey(CreateUser, on_delete=models.CASCADE, null=True, blank=True)
    rating = models.PositiveSmallIntegerField(null=True, choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])
    text = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('object_name', 'user')

