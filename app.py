import streamlit as st

from calculator import calculate_damage_result
from data import armors, bullet_levels, weapons


st.set_page_config(
    page_title="武器伤害与致死时间计算器",
    page_icon="🎯",
    layout="centered",
)


def format_bullet_level(bullet):
    return f"{bullet['bullet_level']} 级子弹"


def format_armor(armor):
    return (
        f"{armor['name']} "
        f"(等级 {armor['armor_level']} / 耐久 {armor['durability']})"
    )


st.title("武器伤害与致死时间计算器")

with st.container():
    weapon = st.selectbox(
        "武器类型",
        weapons,
        format_func=lambda item: item["name"],
    )
    bullet = st.selectbox(
        "子弹等级",
        bullet_levels,
        format_func=format_bullet_level,
    )
    armor = st.selectbox(
        "护甲等级",
        armors,
        format_func=format_armor,
    )

if st.button("计算", type="primary", use_container_width=True):
    result = calculate_damage_result(weapon, bullet, armor)

    st.subheader("计算结果")
    col1, col2 = st.columns(2)
    col1.metric("DPS 肉伤", f"{result['flesh_dps']:.2f}")
    col2.metric("DPS 甲伤", f"{result['armor_dps']:.2f}")

    col3, col4 = st.columns(2)
    col3.metric(
        "不穿护甲致死时间",
        f"{result['unarmored_time_to_kill']:.2f}",
    )
    col4.metric(
        "穿护甲致死时间",
        f"{result['armored_time_to_kill']:.2f}",
    )

    with st.expander("当前选择"):
        st.write(f"武器：{weapon['name']}")
        st.write(format_bullet_level(bullet))
        st.write(format_armor(armor))
        st.write(f"甲伤倍率：{result['armor_damage_multiplier']:.2f}")
        st.caption("穿护甲致死时间会根据子弹等级、护甲等级和护甲耐久计算。")
