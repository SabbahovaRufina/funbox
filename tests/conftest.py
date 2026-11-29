import pytest
from app.game.models import (
    GameSession, Catastrophe, PlayerState, PlayerCard, Phase,
)

CARDS_PER_PLAYER = 8

def make_cards(pid: str, n: int = CARDS_PER_PLAYER) -> list[PlayerCard]:
    return [
        PlayerCard(id=f"{pid}:c{i}", field="profession", title=f"Card {i}")
        for i in range(n)
    ]

@pytest.fixture
def make_game():
    """Фабрика для создания игры с N игроками."""
    def _make(n_players: int = 2) -> GameSession:
        players = {
            f"p{i}": PlayerState(
                player_id=f"p{i}",
                role_tag="neutral",
                gender="male",
                cards=make_cards(f"p{i}"),
            )
            for i in range(n_players)
        }
        return GameSession(
            code="TEST",
            catastrophe=Catastrophe(title="t", description="d", role_tags=["medical"]),
            capacity=max(1, n_players // 2),
            roles=[],
            players=players,
            phase=Phase.SETUP,
        )
    return _make