"""
Plant InformaTree - Plant Information Database
----------------------------------------------
Independent plant-care module. Safe to import into the main Streamlit app.

Public interface:
    get_plant_info(plant_name) -> dict | None

Plant-care guidance is general. Actual watering and sunlight needs vary with
climate, season, pot size, soil, and growing conditions.
"""

PLANT_DATABASE = {
    "money plant": {
        "plant_name": "Money Plant",
        "scientific_name": "Epipremnum aureum",
        "watering": "Water when the top 2-3 cm of soil feels dry. Avoid waterlogging.",
        "sunlight": "Bright, indirect sunlight; tolerates moderate low light.",
        "light_level": "low to bright indirect",
        "soil": "Loose, well-draining potting mix.",
        "maintenance": "Low",
        "environment": ["Indoor", "Balcony"],
        "price_range": "Approx. ₹50-₹250",
        "min_price": 50,
        "max_price": 250,
        "water_interval_days": 7,
        "description": "A popular trailing houseplant with heart-shaped leaves."
    },
    "snake plant": {
        "plant_name": "Snake Plant",
        "scientific_name": "Dracaena trifasciata",
        "watering": "Allow the soil to dry out completely before watering.",
        "sunlight": "Indirect light; tolerates low light and some gentle morning sun.",
        "light_level": "low to bright indirect",
        "soil": "Very well-draining cactus or succulent mix.",
        "maintenance": "Low",
        "environment": ["Indoor", "Balcony"],
        "price_range": "Approx. ₹100-₹500",
        "min_price": 100,
        "max_price": 500,
        "water_interval_days": 14,
        "description": "An upright, hardy plant that stores water in its leaves."
    },
    "zz plant": {
        "plant_name": "ZZ Plant",
        "scientific_name": "Zamioculcas zamiifolia",
        "watering": "Let the potting mix dry out between waterings.",
        "sunlight": "Low to bright indirect light; avoid harsh direct sun.",
        "light_level": "low to bright indirect",
        "soil": "Well-draining potting mix.",
        "maintenance": "Low",
        "environment": ["Indoor"],
        "price_range": "Approx. ₹200-₹700",
        "min_price": 200,
        "max_price": 700,
        "water_interval_days": 14,
        "description": "A foliage plant with glossy leaves and good tolerance of indoor conditions."
    },
    "peace lily": {
        "plant_name": "Peace Lily",
        "scientific_name": "Spathiphyllum wallisii",
        "watering": "Keep the soil lightly moist, but never leave the pot standing in water.",
        "sunlight": "Bright, indirect light; tolerates moderate shade.",
        "light_level": "low to medium indirect",
        "soil": "Moisture-retentive but well-draining potting mix.",
        "maintenance": "Medium",
        "environment": ["Indoor"],
        "price_range": "Approx. ₹150-₹600",
        "min_price": 150,
        "max_price": 600,
        "water_interval_days": 5,
        "description": "A flowering indoor plant with broad green leaves."
    },
    "spider plant": {
        "plant_name": "Spider Plant",
        "scientific_name": "Chlorophytum comosum",
        "watering": "Water when the top layer of soil begins to dry.",
        "sunlight": "Bright, indirect sunlight; avoid intense afternoon sun.",
        "light_level": "medium to bright indirect",
        "soil": "Well-draining general-purpose potting mix.",
        "maintenance": "Low",
        "environment": ["Indoor", "Balcony"],
        "price_range": "Approx. ₹80-₹300",
        "min_price": 80,
        "max_price": 300,
        "water_interval_days": 7,
        "description": "A beginner-friendly plant that produces small plantlets on arching stems."
    },
    "aloe vera": {
        "plant_name": "Aloe Vera",
        "scientific_name": "Aloe vera",
        "watering": "Water deeply, then allow the soil to dry completely before watering again.",
        "sunlight": "Bright light with several hours of gentle direct sunlight.",
        "light_level": "bright",
        "soil": "Sandy, sharply draining cactus or succulent mix.",
        "maintenance": "Low",
        "environment": ["Indoor", "Balcony", "Outdoor"],
        "price_range": "Approx. ₹50-₹250",
        "min_price": 50,
        "max_price": 250,
        "water_interval_days": 14,
        "description": "A succulent with thick, water-storing leaves."
    },
    "areca palm": {
        "plant_name": "Areca Palm",
        "scientific_name": "Dypsis lutescens",
        "watering": "Water when the top layer begins to dry; do not keep roots waterlogged.",
        "sunlight": "Bright, filtered or indirect sunlight.",
        "light_level": "medium to bright indirect",
        "soil": "Rich, well-draining potting mix.",
        "maintenance": "Medium",
        "environment": ["Indoor", "Balcony"],
        "price_range": "Approx. ₹250-₹1,000",
        "min_price": 250,
        "max_price": 1000,
        "water_interval_days": 6,
        "description": "A feathery palm often grown as an indoor or patio plant."
    },
    "tulsi": {
        "plant_name": "Tulsi",
        "scientific_name": "Ocimum tenuiflorum",
        "watering": "Water when the top layer of soil starts to dry; avoid soggy soil.",
        "sunlight": "At least 4-6 hours of sunlight is generally beneficial.",
        "light_level": "bright",
        "soil": "Fertile, well-draining soil.",
        "maintenance": "Medium",
        "environment": ["Balcony", "Outdoor"],
        "price_range": "Approx. ₹30-₹150",
        "min_price": 30,
        "max_price": 150,
        "water_interval_days": 2,
        "description": "A commonly grown aromatic herb that prefers warmth and good sunlight."
    },
    "hibiscus": {
        "plant_name": "Hibiscus",
        "scientific_name": "Hibiscus rosa-sinensis",
        "watering": "Keep soil evenly moist during active growth, without waterlogging.",
        "sunlight": "Several hours of direct sunlight help support flowering.",
        "light_level": "bright",
        "soil": "Fertile, well-draining soil rich in organic matter.",
        "maintenance": "Medium",
        "environment": ["Balcony", "Outdoor", "Garden"],
        "price_range": "Approx. ₹80-₹400",
        "min_price": 80,
        "max_price": 400,
        "water_interval_days": 2,
        "description": "A flowering shrub available in many flower colours."
    },
    "jasmine": {
        "plant_name": "Jasmine",
        "scientific_name": "Jasminum sambac",
        "watering": "Water when the upper soil begins to dry; adjust during hot weather.",
        "sunlight": "Bright light and several hours of sunlight encourage flowering.",
        "light_level": "bright",
        "soil": "Well-draining, moderately fertile soil.",
        "maintenance": "Medium",
        "environment": ["Balcony", "Outdoor", "Garden"],
        "price_range": "Approx. ₹80-₹350",
        "min_price": 80,
        "max_price": 350,
        "water_interval_days": 2,
        "description": "A fragrant flowering plant commonly grown in pots and gardens."
    },
    "rose": {
        "plant_name": "Rose",
        "scientific_name": "Rosa spp.",
        "watering": "Water at the base when the upper soil starts to dry; avoid frequent leaf wetting.",
        "sunlight": "Usually needs around 6 or more hours of direct sunlight.",
        "light_level": "bright",
        "soil": "Fertile, well-draining soil with organic matter.",
        "maintenance": "High",
        "environment": ["Balcony", "Outdoor", "Garden"],
        "price_range": "Approx. ₹100-₹500",
        "min_price": 100,
        "max_price": 500,
        "water_interval_days": 2,
        "description": "A flowering shrub that benefits from sunlight, pruning, and regular care."
    },
    "tomato": {
        "plant_name": "Tomato",
        "scientific_name": "Solanum lycopersicum",
        "watering": "Keep soil consistently moist, not soggy; water near the base.",
        "sunlight": "Full sun, generally 6-8 hours daily.",
        "light_level": "bright",
        "soil": "Fertile, well-draining soil with compost.",
        "maintenance": "Medium",
        "environment": ["Balcony", "Outdoor", "Garden"],
        "price_range": "Approx. ₹20-₹100 for seeds; plants may cost more",
        "min_price": 20,
        "max_price": 100,
        "water_interval_days": 1,
        "description": "A warm-season vegetable that needs sunlight, support, and regular moisture."
    },
}

# Common names and spelling variants mapped to the canonical database keys.
ALIASES = {
    "moneyplant": "money plant",
    "pothos": "money plant",
    "sansevieria": "snake plant",
    "mother in laws tongue": "snake plant",
    "zz": "zz plant",
    "peace-lily": "peace lily",
    "spider": "spider plant",
    "tulasi": "tulsi",
    "holy basil": "tulsi",
    "china rose": "hibiscus",
    "jasmine sambac": "jasmine",
    "tomato plant": "tomato",
}


def _normalise_name(plant_name):
    """Normalise a user/model-supplied plant name for lookup."""
    if not isinstance(plant_name, str):
        return None
    name = " ".join(plant_name.strip().lower().replace("_", " ").replace("-", " ").split())
    return ALIASES.get(name, name)


def get_plant_info(plant_name):
    """
    Return plant information as a dictionary, or None if not found.

    Example:
        info = get_plant_info("Money Plant")
    """
    key = _normalise_name(plant_name)
    if key is None:
        return None

    info = PLANT_DATABASE.get(key)
    return info.copy() if info else None


if __name__ == "__main__":
    # Small independent smoke test.
    test_names = ["Money Plant", "snake_plant", "holy basil", "unknown plant", None]
    for name in test_names:
        result = get_plant_info(name)
        print(f"{name!r}: {'FOUND - ' + result['plant_name'] if result else 'NOT FOUND'}")
