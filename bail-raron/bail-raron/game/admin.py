from django.contrib import admin

from .models import Game, GamePlayer


class GamePlayerInline(admin.TabularInline):
    model = GamePlayer
    extra = 2


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    inlines = [GamePlayerInline]
