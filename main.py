import random
import json
from pathlib import Path

SAVE_FILE = Path("save.json")

COUNTRIES = {
    "united states": {
        "influence": 95,
        "values": {"security", "economy", "democracy"},
        "allies": ("United Kingdom", "France", "Germany", "Japan")
    },

    "Brazil": {

        "influence": 75,

        "values": ["climate", "diplomacy", "economy"],

        "allies": ["Portugal", "France", "Germany"],

    },

    "Portugal": {

        "influence": 60,

        "values": ["diplomacy", "human_rights", "economy"],

        "allies": ["Brazil", "France", "Germany"],

    },

    "China": {

        "influence": 95,

        "values": ["economy", "sovereignty", "security"],

        "allies": ["Russia"],

    },

    "Russia": {

        "influence": 90,

        "values": ["security", "sovereignty"],

        "allies": ["China"],

    },

    "France": {

        "influence": 80,

        "values": ["human_rights", "climate", "diplomacy"],

        "allies": ["United States", "Germany", "Brazil", "Portugal"],

    },

    "Germany": {

        "influence": 78,

        "values": ["economy", "climate", "human_rights"],

        "allies": ["France", "United States", "Brazil", "Portugal"],

    },

    "India": {

        "influence": 82,

        "values": ["economy", "sovereignty", "diplomacy"],

        "allies": [],

    },

    "Japan": {

        "influence": 72,

        "values": ["security", "economy", "diplomacy"],

        "allies": ["United States"],

    },

    "United Kingdom": {

        "influence": 76,

        "values": ["security", "democracy", "economy"],

        "allies": ["United States", "France"],

    },

}
