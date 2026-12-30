from django.db import models
class Order(models.Model):
    order_id = models.CharField(max_length=6, unique=True)
    def __str__(self):
        return self.order_id
class Reservation(models.Model):
    restaurant_id = models.PositiveIntegerField()
    reservation_date = models.DateField()
    time_slot = models.TimeField()
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["restaurant_id", "reservation_date", "time_slot"],
                name="unique_restaurant_reservation_slot",
            )
        ]
