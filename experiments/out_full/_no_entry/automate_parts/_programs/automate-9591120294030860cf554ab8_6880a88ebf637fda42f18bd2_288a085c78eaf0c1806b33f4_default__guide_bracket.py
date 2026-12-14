import math

import sand3d as s3d


def guide_bracket_alone():
    b0 = guide_bracket_body()
    return s3d.assembly("guide_bracket_alone", b0)


def guide_bracket_body():
    return s3d.group(
        "guide_bracket_body",
        s3d.transform(guide_bracket("guide_bracket"), x=0, y=0, z=190, rx=0, ry=0, rz=0),
    )


def guide_bracket(
    name,
    w=1600,
    d=1205,
    h=380,
    t=30,
    leg=400,
    radius=200,
    block_w=472.22,
    block_d=513.81,
    rail_end=372.22,
    rail_d=160,
    notch=295,
    notch_angle=40,
    notch_x=-577.54,
    notch_y=331.53,
):
    ymax = d / 2
    cx = -w / 2 + leg + radius
    cy = ymax - leg - radius / 2 - radius
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + leg, -d / 2),
            (-w / 2 + leg, cy),
            s3d.arc(center=(cx, cy), r=radius, start=180, end=90),
            (w / 2, cy + radius),
            (w / 2, ymax),
            (-w / 2, ymax),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    left = -w / 2
    right = left + block_w
    low = ymax - block_d
    angle = math.radians(notch_angle)
    corner_x = notch_x + notch / 2 * (math.sin(angle) - math.cos(angle))
    corner_y = notch_y - notch / 2 * (math.sin(angle) + math.cos(angle))
    bottom_x = corner_x + (low - corner_y) / math.tan(angle)
    edge_y = corner_y + (right - corner_x) * math.tan(angle)
    tower = s3d.at(
        s3d.extrude(
            "tower",
            s3d.poly([(left, low), (bottom_x, low), (right, edge_y), (right, ymax), (left, ymax)]),
            h - t,
        ),
        z=-h / 2 + t,
    )
    tower = diagonal_recess(tower, notch, notch_angle, notch_x, notch_y, h / 2 - t, h - 3 * t)
    rail = s3d.at(
        s3d.box("rail", rail_end - right, rail_d, h / 2 - t),
        x=(right + rail_end) / 2,
        y=ymax - rail_d / 2,
        z=-h / 2 + t,
    )
    return s3d.join(base, tower, rail)


def diagonal_recess(ob, width, angle, x, y, top, depth):
    frame = s3d.Frame((x, y, top), normal=(0, 0, 1)).turn(rz=angle)
    return s3d.pocket(ob, s3d.rect(width, width), depth=depth, on=frame)
