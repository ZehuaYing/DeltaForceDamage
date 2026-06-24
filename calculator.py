"""Calculation helpers for the weapon damage calculator."""

from math import ceil


def get_armor_damage_multiplier(bullet_level, armor_level):
    """Return armor damage multiplier for a bullet and armor level pair."""
    if bullet_level >= 5:
        return 1.1

    if bullet_level == 4:
        return 1.0 if armor_level <= 5 else 0.6

    if bullet_level == 3:
        if armor_level <= 4:
            return 0.9
        if armor_level == 5:
            return 0.5
        return 0.4

    if bullet_level == 2:
        if armor_level <= 3:
            return 0.7
        if armor_level == 4:
            return 0.5
        if armor_level == 5:
            return 0.4
        return 0.3

    if armor_level <= 2:
        return 0.6
    if armor_level == 3:
        return 0.4
    if armor_level == 4:
        return 0.3
    return 0.2


def calculate_armored_time_to_kill(weapon, bullet, armor):
    """Calculate armored TTK by simulating shots against armor and health."""
    health = 100
    total_flesh_damage = 0
    remaining_armor = armor["durability"]
    shots_to_kill = 0
    armor_damage = weapon["armor_damage"] * get_armor_damage_multiplier(
        bullet["bullet_level"],
        armor["armor_level"],
    )

    if bullet["bullet_level"] < armor["armor_level"]:
        flesh_damage_rate = 0
    elif bullet["bullet_level"] == armor["armor_level"]:
        flesh_damage_rate = 0.5
    else:
        flesh_damage_rate = 0.75

    while total_flesh_damage < health:
        shots_to_kill += 1

        if remaining_armor <= 0:
            total_flesh_damage += weapon["flesh_damage"]
            continue

        if armor_damage > remaining_armor:
            overflow_ratio = (armor_damage - remaining_armor) / armor_damage
            total_flesh_damage += weapon["flesh_damage"] * overflow_ratio
        else:
            total_flesh_damage += weapon["flesh_damage"] * flesh_damage_rate

        remaining_armor -= armor_damage

    return (shots_to_kill - 1) * 60 / weapon["fire_rate"]


def calculate_damage_result(weapon, bullet, armor):
    """Return DPS and time-to-kill values for a selected weapon."""
    health = 100
    armor_damage_multiplier = get_armor_damage_multiplier(
        bullet["bullet_level"],
        armor["armor_level"],
    )
    flesh_dps = weapon["flesh_damage"] * weapon["fire_rate"] / 60
    armor_dps = weapon["armor_damage"] * weapon["fire_rate"] / 60
    unarmored_shots_to_kill = ceil(health / weapon["flesh_damage"])
    unarmored_time_to_kill = (unarmored_shots_to_kill - 1) * 60 / weapon["fire_rate"]
    armored_time_to_kill = calculate_armored_time_to_kill(weapon, bullet, armor)

    return {
        "flesh_dps": round(flesh_dps, 2),
        "armor_dps": round(armor_dps, 2),
        "armor_damage_multiplier": round(armor_damage_multiplier, 2),
        "unarmored_time_to_kill": round(unarmored_time_to_kill, 2),
        "armored_time_to_kill": round(armored_time_to_kill, 2),
    }
