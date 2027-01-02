from django.shortcuts import render

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .models import Game
from random import randint


@login_required
@require_http_methods(["GET", "POST"])
def play(request, game_id):
    game = get_object_or_404(Game, pk=game_id, players__user=request.user)
    players = list(game.players.select_related("user").order_by("seat"))
    current_player = next(
        player for player in players if player.user_id == request.user.pk
    )
    turns = game.prototype_turns

    turn_number = len(turns) + 1
    active_player = players[len(turns) % len(players)]
    can_end_turn = request.user.pk == active_player.user_id

    if request.method == "POST":
        if not can_end_turn or request.POST.get("turn") != str(turn_number):
            return redirect("play", game_id=game.pk)

        current_turn = Game.objects.filter(pk=game.pk, prototype_turns=turns)
        action = request.POST.get("action")

        if action == "roll" and game.prototype_roll is None:
            current_turn.filter(prototype_roll__isnull=True).update(
                prototype_roll=randint(1, 6)
            )
        elif action == "end" and game.prototype_roll is not None:
            completed_turn = {
                "number": turn_number,
                "player": request.user.get_username(),
                "roll": game.prototype_roll,
            }
            current_turn.filter(prototype_roll=game.prototype_roll).update(
                prototype_turns=[*turns, completed_turn],
                prototype_roll=None,
            )

        return redirect("play", game_id=game.pk)

    return render(request, "game/play.html", {
        "game": game,
        "turn_number": turn_number,
        "active_player": active_player,
        "current_player": current_player,
        "can_end_turn": can_end_turn,
        "recap": turns[::-1],
        "roll": game.prototype_roll,
    })