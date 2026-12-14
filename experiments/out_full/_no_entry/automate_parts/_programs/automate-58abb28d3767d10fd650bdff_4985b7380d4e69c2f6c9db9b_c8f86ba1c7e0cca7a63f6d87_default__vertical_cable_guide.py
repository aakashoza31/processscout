import math

import sand3d as s3d


def vertical_cable_guide_alone():
    b0 = vertical_cable_guide_body()
    return s3d.assembly("vertical_cable_guide_alone", b0)


def vertical_cable_guide_body():
    return s3d.group(
        "vertical_cable_guide_body",
        s3d.transform(
            vertical_cable_guide("vertical_cable_guide"), x=0, y=0, z=20, rx=0, ry=0, rz=0
        ),
    )


def vertical_cable_guide(
    name,
    width=76.36,
    depth=30,
    height=40,
    wall=5,
    hole_d=5.5,
    lip_rise=9.74,
    flange=20,
    hole_pitch=20,
):
    x = width / 2
    y = depth / 2
    radius = wall / 2
    angle = 15
    tip_x = -x + radius
    tip_y = -y + lip_rise
    base_x = tip_x + (lip_rise - radius) * math.tan(math.radians(angle))
    inner_x = tip_x + radius * math.cos(math.radians(angle))
    inner_y = tip_y + radius * math.sin(math.radians(angle))
    foot_x = inner_x + (inner_y - (-y + wall)) * math.tan(math.radians(angle))
    outline = s3d.poly(
        [
            (base_x, -y),
            (x - flange + wall, -y),
            (x - flange + wall, y - wall),
            (x, y - wall),
            (x, y),
            (x - flange, y),
            (x - flange, -y + wall),
            (foot_x, -y + wall),
            (inner_x, inner_y),
            s3d.arc(center=(tip_x, tip_y), r=radius, start=angle, end=180 + angle),
            s3d.arc(center=(base_x, -y + radius), r=radius, start=180 + angle, end=270),
        ]
    )
    guide = s3d.extrude(name, outline, height, both=True)
    guide = bottom_loop(guide, x, y, height, wall, flange)
    return mounting_bores(guide, x, y, wall, flange, hole_d, hole_pitch)


def bottom_loop(guide, x, y, height, wall, flange):
    strap = s3d.at(
        s3d.extrude("retaining_loop", s3d.rect(flange, 2 * y, r=wall / 2), wall),
        x=x - flange / 2,
        z=-height / 2,
    )
    guide = s3d.join(guide, strap)
    opening = s3d.Frame((x - flange / 2 + wall / 4, -wall / 4, -height / 2 + wall))
    return s3d.pocket(
        guide,
        s3d.rect(flange - wall - wall / 2, 2 * y - wall - wall / 2, r=wall / 2),
        depth=wall,
        on=opening,
    )


def mounting_bores(guide, x, y, wall, flange, hole_d, pitch):
    frame = s3d.Frame((x - flange / 2, y, wall / 2), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.hole(guide, hole_d, on=s3d.grid(1, 2, 0, pitch, on=frame), depth=wall)
