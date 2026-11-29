from app.game import reveal as R


def test_reveal_one_card_ok(make_game):
    g = make_game(2)
    R.start_reveal_round(g, duration=60)
    pid = R.current_player_id(g)

    cid = g.players[pid].cards[0].id
    res = R.apply_reveal(g, pid, [cid])

    assert res.ok
    assert res.revealed == [cid]
    assert res.auto is False
    assert cid in g.revealed[pid]


def test_manual_reveal_does_not_advance(make_game):
    """Ручное раскрытие не двигает ход, ждём таймаут."""
    g = make_game(2)
    rr = R.start_reveal_round(g, duration=60)
    pid = R.current_player_id(g)

    R.apply_reveal(g, pid, [g.players[pid].cards[0].id])

    assert rr.current_index == 0  # Ход остался на месте!
    assert R.current_player_id(g) == pid


def test_limit_respected(make_game):
    """Нельзя раскрыть больше карт, чем позволяет лимит."""
    g = make_game(2)
    R.start_reveal_round(g, duration=60)  # Лимит = 3
    pid = R.current_player_id(g)

    cids = [c.id for c in g.players[pid].cards[:5]]  # Просим 5
    res = R.apply_reveal(g, pid, cids)

    assert len(res.revealed) == 3  # Получили только 3


def test_auto_advances_to_next_player(make_game):
    """Таймаут (auto=True) передает ход следующему."""
    g = make_game(2)
    R.start_reveal_round(g, duration=60)
    pid = R.current_player_id(g)

    res = R.apply_reveal(g, pid, [], auto=True)

    assert res.auto is True
    assert res.round_finished is False
    assert res.next_player_id is not None
    assert res.next_player_id != pid
    assert R.current_player_id(g) == res.next_player_id

