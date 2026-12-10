from scripts.backtest import _position_exit_levels


def test_position_exit_levels_use_persisted_stop_loss_and_take_profit_keys():
    position = {
        "stop_loss": 98.5,
        "take_profit": 104.0,
        "entry_fill": 100.0,
        "direction": "LONG",
    }

    assert _position_exit_levels(position) == (98.5, 104.0)
