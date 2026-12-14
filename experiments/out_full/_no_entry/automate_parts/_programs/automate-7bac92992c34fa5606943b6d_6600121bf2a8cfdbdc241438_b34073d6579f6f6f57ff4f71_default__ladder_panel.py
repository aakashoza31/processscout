import math

import sand3d as s3d


def ladder_panel_alone():
    b0 = ladder_panel_body()
    return s3d.assembly("ladder_panel_alone", b0)


def ladder_panel_body():
    return s3d.group(
        "ladder_panel_body",
        s3d.transform(ladder_panel("ladder_panel"), x=0, y=0, z=90, rx=0, ry=0, rz=0),
    )


def ladder_panel(name, w=90, t=5, h=180):
    rail_w = t
    inset = w / 6
    bottom_x = w / 2
    top_x = inset + rail_w / 2
    rail_profile = s3d.poly(
        [
            (-bottom_x, -h / 2),
            (-bottom_x + rail_w, -h / 2),
            (-top_x + rail_w, h / 2),
            (-top_x, h / 2),
        ]
    )
    left = s3d.at(s3d.extrude("rail", rail_profile, t, both=True), rx=90)
    rung_h = h / 18
    rung_parts = []
    for z in (-60, -30, 0, 30, 60):
        half = w / 2 - inset * (z + h / 2) / h - rail_w
        spread = inset * rung_h / (2 * h)
        profile = s3d.poly(
            [
                (-half - spread, -rung_h / 2),
                (half + spread, -rung_h / 2),
                (half - spread, rung_h / 2),
                (-half + spread, rung_h / 2),
            ]
        )
        rung_parts.append(s3d.at(s3d.extrude("rung", profile, t, both=True), rx=90, z=z))
    right = s3d.transform(s3d.copy(left), mirror="x")
    return s3d.join(left, right, *rung_parts)
