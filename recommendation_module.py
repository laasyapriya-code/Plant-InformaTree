from plant_database import PLANT_DATABASE

HOUSING_MAP = {
    "indoor": {"Indoor"},
    "low lighting area": {"Indoor"},
    "apartment": {"Indoor", "Balcony"},
    "balcony": {"Balcony", "Indoor"},
    "terrace garden": {"Balcony", "Outdoor", "Garden"},
    "terrace": {"Balcony", "Outdoor", "Garden"},
    "independent house": {"Indoor", "Balcony", "Outdoor", "Garden"},
    "outdoor": {"Outdoor", "Garden"},
    "garden": {"Garden", "Outdoor"},
}

MAINTENANCE_RANK = {"low": 1, "medium": 2, "high": 3}


def _norm(value):
    if value is None:
        return ""
    return " ".join(
        str(value).strip().lower().replace("_", " ").replace("-", " ").split()
    )


def _match_sunlight(pref_sun, light_level):
    if not pref_sun:
        return True, None

    pref = _norm(pref_sun)
    level = _norm(light_level)

    if pref in ("low", "low light", "shade"):
        if "low" in level:
            return True, "tolerates low light"
        return False, None

    if pref in ("medium", "moderate", "indirect", "bright indirect"):
        if "low" in level or "medium" in level or "indirect" in level:
            return True, "fits indirect or moderate light"
        return False, None

    if pref in ("bright", "full sun", "direct", "direct sunlight", "high"):
        if "bright" in level:
            return True, "thrives in bright light"
        return False, None

    if pref in level:
        return True, f"matches {pref} light"

    return False, None


def _match_soil(pref_soil, plant_soil):
    if not pref_soil:
        return True, None

    pref = _norm(pref_soil)
    soil = _norm(plant_soil)

    groups = {
        "sandy": ("sandy", "cactus", "succulent"),
        "cactus": ("cactus", "succulent", "sandy"),
        "succulent": ("succulent", "cactus", "sandy"),
        "well draining": ("well draining", "draining", "loose"),
        "loamy": ("well draining", "fertile", "rich", "loose"),
        "fertile": ("fertile", "rich", "compost", "organic"),
        "moist": ("moisture", "rich", "fertile"),
    }

    tokens = groups.get(pref, (pref,))

    if any(token in soil for token in tokens):
        return True, f"compatible with {pref} soil"

    return False, None


def _match_environment(pref_env, plant_envs):
    if not pref_env:
        return True, None

    pref = _norm(pref_env)
    allowed_envs = HOUSING_MAP.get(pref)

    if allowed_envs is None:
        allowed_envs = {pref.title()}

    plant_env_set = set(plant_envs)
    overlap = sorted(plant_env_set & allowed_envs)

    if overlap:
        return True, f"suitable for {', '.join(overlap)}"

    return False, None


def _match_maintenance(pref_maint, plant_maint):
    if not pref_maint:
        return True, None

    pref = _norm(pref_maint)
    plant_level = _norm(plant_maint)

    if pref not in MAINTENANCE_RANK or plant_level not in MAINTENANCE_RANK:
        return pref == plant_level, f"{plant_maint.lower()} maintenance"

    if MAINTENANCE_RANK[plant_level] <= MAINTENANCE_RANK[pref]:
        return True, f"{plant_maint.lower()} maintenance"

    return False, None


def recommend_plants(preferences):
    if not isinstance(preferences, dict):
        return []

    raw_budget = preferences.get("budget")
    budget = None

    if raw_budget is not None and raw_budget != "":
        try:
            budget = float(raw_budget)
            if budget < 0:
                return []
        except (TypeError, ValueError):
            return []

    location = str(preferences.get("location", "")).strip()
    soil = preferences.get("soil") or preferences.get("soil_type")
    environment = (
        preferences.get("housing")
        or preferences.get("environment")
        or preferences.get("housing_type")
    )
    sunlight = preferences.get("sunlight")
    maintenance = preferences.get("maintenance")

    suitable_plants = []

    for info in PLANT_DATABASE.values():
        reasons = []
        score = 0

        # BUDGET FILTER
        # Only recommend plants whose maximum estimated price
        # is within the user's budget.
        if budget is not None:
            if info["max_price"] <= budget:
                score += 2
                reasons.append(
                    f"estimated price range ({info['price_range']}) "
                    f"is within your ₹{int(budget)} budget"
                )
            else:
                continue

        # HOUSING / ENVIRONMENT FILTER
        env_ok, env_reason = _match_environment(
            environment, info["environment"]
        )

        if environment:
            if env_ok:
                score += 2
                reasons.append(env_reason)
            else:
                continue

        # SUNLIGHT FILTER
        sun_ok, sun_reason = _match_sunlight(
            sunlight, info["light_level"]
        )

        if sunlight:
            if sun_ok:
                score += 2
                reasons.append(sun_reason)
            else:
                continue

        # MAINTENANCE FILTER
        maint_ok, maint_reason = _match_maintenance(
            maintenance, info["maintenance"]
        )

        if maintenance:
            if maint_ok:
                score += 2
                reasons.append(maint_reason)
            else:
                continue

        # SOIL COMPATIBILITY
        soil_ok, soil_reason = _match_soil(
            soil, info["soil"]
        )

        if soil:
            if soil_ok:
                score += 1
                reasons.append(soil_reason)
            else:
                # Soil mismatch is reported, not silently ignored.
                reasons.append(
                    "soil preference may need adjustment for this plant"
                )

        # LOCATION NOTE
        if location:
            reasons.append(
                f"check local seasonal heat/rain in {location} "
                "when adjusting watering"
            )

        if not reasons:
            reasons.append(
                f"{info['maintenance'].lower()}-maintenance plant "
                f"for {', '.join(info['environment'])}"
            )

        entry = info.copy()
        entry["environment"] = list(info["environment"])
        entry["score"] = score
        entry["reasons"] = reasons
        entry["match_summary"] = "; ".join(reasons) + "."

        suitable_plants.append(entry)

    suitable_plants.sort(
        key=lambda item: (
            -item["score"],
            item["min_price"],
            item["plant_name"]
        )
    )

    return suitable_plants


if __name__ == "__main__":

    sample_prefs = {
        "budget": 500,
        "location": "Hyderabad",
        "housing": "Apartment",
        "sunlight": "low",
        "maintenance": "Low",
        "soil": "well-draining",
    }

    results = recommend_plants(sample_prefs)

    print(f"Found {len(results)} recommendations:")

    for plant in results:
        print(
            f"- {plant['plant_name']} ({plant['price_range']}): "
            f"{plant['match_summary']}"
        )

    outdoor_prefs = {
        "budget": 300,
        "location": "Hyderabad",
        "housing": "Terrace garden",
        "sunlight": "bright",
        "maintenance": "Medium",
        "soil": "fertile",
    }

    outdoor_results = recommend_plants(outdoor_prefs)

    print(
        f"\nFound {len(outdoor_results)} outdoor recommendations:"
    )

    for plant in outdoor_results:
        print(
            f"- {plant['plant_name']} ({plant['price_range']}): "
            f"{plant['match_summary']}"
        )
