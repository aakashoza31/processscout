import math

import sand3d as s3d


def rotating_annular_cover_alone():
    b0 = rotating_annular_cover_body()
    return s3d.assembly("rotating_annular_cover_alone", b0)


def rotating_annular_cover_body():
    return s3d.group(
        "rotating_annular_cover_body",
        s3d.transform(
            rotating_annular_cover("rotating_annular_cover"), x=0, y=0, z=22.4, rx=0, ry=0, rz=0
        ),
    )


def rotating_annular_cover(
    name,
    width=390,
    depth=420,
    height=44.8,
    crown=26.8,
    radius=26,
    bore=220,
    flat=200,
    axis_y=-16.4,
    boss_pitch=255.42,
    boss_y=-117.21,
    boss_d=30,
    boss_tip=25.69,
):
    r = width / 2
    top = depth - r + axis_y
    plan = s3d.poly(
        [
            (r, axis_y),
            s3d.arc(through=(r * 0.89, top / 2), to=(flat / 2, top)),
            (-flat / 2, top),
            s3d.arc(through=(-r * 0.89, top / 2), to=(-r, axis_y)),
            s3d.arc(center=(0, axis_y), r=r, start=180, end=360),
        ]
    )
    cover = s3d.at(s3d.extrude(name, plan, crown), z=height / 2 - crown)
    cover = rounded_opening(cover, bore, radius)
    return underside_bosses(cover, boss_pitch, boss_y, boss_d, boss_tip, height, crown)


def rounded_opening(cover, bore, radius):
    cover = s3d.hole(cover, bore)
    return s3d.fillet(cover, radius, edges="top")


def underside_bosses(cover, pitch, y, diameter, tip, height, crown):
    tool = s3d.cone("boss", tip, height - crown, d2=diameter)
    tools = s3d.at(tool, on=s3d.grid(2, 1, pitch), y=y, z=-height / 2)
    return s3d.join(cover, tools)
