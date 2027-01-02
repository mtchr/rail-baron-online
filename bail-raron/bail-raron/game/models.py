from django.db import models

from django.conf import settings


class Game(models.Model):
    name = models.CharField(max_length=100)
    prototype_turns = models.JSONField(default=list, editable=False)
    prototype_roll = models.PositiveSmallIntegerField(null=True, editable=False)

    def __str__(self):
        return self.name


class GamePlayer(models.Model):
    game = models.ForeignKey(
        Game, on_delete=models.CASCADE, related_name="players"
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    seat = models.PositiveSmallIntegerField()
    station_code = models.CharField(max_length=64, blank=True, default="")

    class Meta:
        ordering = ["seat"]
        constraints = [
            models.UniqueConstraint(
                fields=["game", "user"], name="unique_user_per_game"
            ),
            models.UniqueConstraint(
                fields=["game", "seat"], name="unique_seat_per_game"
            ),
        ]
