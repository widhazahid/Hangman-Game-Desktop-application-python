WORDS = {
    "Fruits": {
        "apple": "A fruit that can be red or green.",
        "mango": "King of fruits.",
        "banana": "A long yellow fruit.",
        "orange": "A citrus fruit.",
        "grapes": "A fruit that grows in bunches.",
    },
    "Animals": {
        "tiger": "A wild animal with black stripes.",
        "lion": "King of the jungle.",
        "elephant": "The largest land animal.",
        "rabbit": "An animal with long ears.",
        "monkey": "An animal that climbs trees.",
    },
    "Cities": {
        "lahore": "A famous city of Pakistan.",
        "karachi": "The largest city of Pakistan.",
        "islamabad": "The capital of Pakistan.",
        "london": "The capital of England.",
        "paris": "A famous city in France.",
    },
    "Countries": {
        "pakistan": "A country in South Asia.",
        "turkey": "A country between Europe and Asia.",
        "china": "A country in East Asia.",
        "japan": "Land of the Rising Sun.",
        "canada": "A country in North America.",
    },
    "Technology": {
        "python": "A popular programming language.",
        "computer": "An electronic calculating machine.",
        "keyboard": "Used to type letters.",
        "internet": "A worldwide network.",
        "software": "Programs used by computers.",
    },
}
STATS = {
    "history": [],
    "best": 0,
    "streak": 0,
    "record": 0,
    "category": "Fruits",
    "difficulty": "Medium",
    "sound": False,
    "theme": "Slate",
    "timer": True,
    "challenge": False,
}
import json, logging, re, os, tempfile
from pathlib import Path
from copy import deepcopy
from core.game_engine import LEVELS

DATA = Path(__file__).resolve().parents[1] / "data"


def valid_words(d: dict) -> bool:
    """Require playable categories and bounded, nonempty hints."""
    return (
        isinstance(d, dict)
        and bool(d)
        and all(
            isinstance(k, str)
            and 0 < len(k.strip()) <= 24
            and isinstance(v, dict)
            and v
            and all(
                re.fullmatch("[a-z]{1,16}", w)
                and isinstance(h, str)
                and 0 < len(h.strip()) <= 160
                for w, h in v.items()
            )
            for k, v in d.items()
        )
    )


def valid_stats(d: dict) -> bool:
    """Check settings and each completed round."""
    return (
        isinstance(d, dict)
        and all(type(d.get(k)) is type(v) for k, v in STATS.items())
        and d["theme"] in ("Slate", "Ocean")
        and d["difficulty"] in LEVELS
        and min(d["best"], d["record"], d["streak"]) >= 0
        and all(
            isinstance(r, dict)
            and isinstance(r.get("category"), str)
            and r.get("result") in ("Won", "Lost")
            and all(type(r.get(k)) is int and r[k] >= 0 for k in ("points", "seconds"))
            for r in d["history"]
        )
    )


def save(name: str, value: dict) -> bool:
    """Replace the file atomically after a successful write."""
    try:
        DATA.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(
            "w", dir=DATA, delete=False, encoding="utf8"
        ) as f:
            json.dump(value, f, indent=2)
        os.replace(f.name, DATA / (name + ".json"))
        return True
    except (OSError, ValueError, TypeError):
        logging.exception("Save failed")
        return False


def load(name: str) -> dict:
    """Back up malformed files before restoring built-in data."""
    path = DATA / (name + ".json")
    default, check = (WORDS, valid_words) if name == "words" else (STATS, valid_stats)
    try:
        data = json.loads(path.read_text(encoding="utf8"))
        if (
            name == "stats"
            and isinstance(data, dict)
            and data.get("theme") in ("Plum", "Midnight")
        ):
            data["theme"] = "Slate"
        if check(data):
            return data
        raise ValueError("Invalid schema")
    except FileNotFoundError:
        pass
    except (ValueError, TypeError, RecursionError):
        try:
            path.rename(path.with_suffix(".broken"))
        except OSError:
            return deepcopy(default)
    except OSError:
        return deepcopy(default)
    save(name, default)
    return deepcopy(default)
