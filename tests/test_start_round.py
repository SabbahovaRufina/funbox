from app.game import reveal as R
from app.game.models import Phase


def test_first_round_limit_is_3(make_game):
    g = make_game(2)
    rr = R.start_reveal_round(g, duration=60)
    assert rr.round_number == 1
    assert rr.reveal_limit == 3


def test_order_excludes_players_without_cards(make_game):
    g = make_game(2)
    # p0 раскрыл всё, p1 — ничего
    g.revealed["p0"] = [c.id for c in g.players["p0"].cards]

    rr = R.start_reveal_round(g, duration=60)

    assert "p0" not in rr.order
    assert "p1" in rr.order


def test_phase_set_to_reveal(make_game):
    g = make_game(2)
    R.start_reveal_round(g, duration=60)
    assert g.phase == Phase.REVEAL


