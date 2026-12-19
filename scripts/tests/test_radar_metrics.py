import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "radar_metrics", pathlib.Path(__file__).resolve().parents[1] / "radar-metrics.py"
)
rm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rm)

PRICES = {
    "zai": {"models": {"glm-5.3-flash": {"cost": {"input": 0.1, "output": 0.4}}}},
    "anthropic": {"models": {"claude-sonnet-5-5": {"cost": {"input": 3, "output": 15}}}},
}


def test_price_finds_model_of_any_provider():
    # A week can mix models (provider switch mid-week), so pricing must not be tied to one provider.
    assert rm.model_price(PRICES, "glm-5.3-flash") == {"input": 0.1, "output": 0.4}
    assert rm.model_price(PRICES, "claude-sonnet-5-5") == {"input": 3, "output": 15}


def test_price_resolves_claude_code_alias():
    # The Claude subscription provider logs the CLI alias ("sonnet"), not the full model id.
    assert rm.model_price(PRICES, "sonnet") == {"input": 3, "output": 15}


def test_price_unknown_model_is_none():
    assert rm.model_price(PRICES, "mystery") is None
    assert rm.model_price(PRICES, "") is None
