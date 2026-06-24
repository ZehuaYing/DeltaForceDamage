"""Calculation helpers for the weapon damage calculator."""

from math import ceil


def calculate_armored_time_to_kill(weapon, bullet, armor):
    """Calculate armored TTK by simulating shots against armor and health."""
    health = 100
    total_flesh_damage = 0
    remaining_armor = armor["durability"]
    shots_to_kill = 0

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

        if weapon["armor_damage"] > remaining_armor:
            overflow_ratio = (weapon["armor_damage"] - remaining_armor) / weapon["armor_damage"]
            total_flesh_damage += weapon["flesh_damage"] * overflow_ratio
        else:
            total_flesh_damage += weapon["flesh_damage"] * flesh_damage_rate

        remaining_armor -= weapon["armor_damage"]

    return (shots_to_kill - 1) * 60 / weapon["fire_rate"]


def calculate_damage_result(weapon, bullet, armor):
    """Return DPS and time-to-kill values for a selected weapon."""
    health = 100
    flesh_dps = weapon["flesh_damage"] * weapon["fire_rate"] / 60
    armor_dps = weapon["armor_damage"] * weapon["fire_rate"] / 60
    unarmored_shots_to_kill = ceil(health / weapon["flesh_damage"])
    unarmored_time_to_kill = (unarmored_shots_to_kill - 1) * 60 / weapon["fire_rate"]
    armored_time_to_kill = calculate_armored_time_to_kill(weapon, bullet, armor)

    return {
        "flesh_dps": round(flesh_dps, 2),
        "armor_dps": round(armor_dps, 2),
        "unarmored_time_to_kill": round(unarmored_time_to_kill, 2),
        "armored_time_to_kill": round(armored_time_to_kill, 2),
    }
