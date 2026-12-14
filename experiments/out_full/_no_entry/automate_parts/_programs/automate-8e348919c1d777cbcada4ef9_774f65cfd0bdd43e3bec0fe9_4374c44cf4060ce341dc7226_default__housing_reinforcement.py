import math

import sand3d as s3d


def housing_reinforcement_alone():
    b0 = housing_reinforcement_body()
    return s3d.assembly("housing_reinforcement_alone", b0)


def housing_reinforcement_body():
    return s3d.group(
        "housing_reinforcement_body",
        s3d.transform(
            housing_reinforcement("housing_reinforcement"), x=0, y=0, z=14, rx=0, ry=0, rz=0
        ),
    )


def housing_reinforcement(
    name,
    width=43.6,
    height=28,
    depth=10,
    wall=1.9,
    radius=6,
    key_width=4,
    key_depth=3,
    key_y=13.7,
    key_angle=10,
):
    outer = s3d.extrude(name, s3d.rect(width, height, r=radius), depth, both=True)
    inner = s3d.extrude(
        "opening", s3d.rect(width - 2 * wall, height - 2 * wall, r=4), depth + 2, both=True
    )
    frame = s3d.cut(outer, inner)
    upper = reinforcement_key(key_width, key_depth, key_angle, depth)
    upper = s3d.at(upper, x=key_y, y=height / 2 - wall - key_depth / 2)
    lower = s3d.transform(s3d.copy(upper), mirror="y")
    side = reinforcement_key(key_width, key_depth, key_angle, depth)
    side = s3d.at(side, rz=90, x=-width / 2 + wall + key_depth / 2)
    frame = s3d.join(frame, upper, lower, side)
    return s3d.at(frame, rx=90, rz=90)


def reinforcement_key(width, reach, angle, depth):
    narrow = width - 2 * reach * math.tan(math.radians(angle))
    outline = s3d.poly(
        [
            (-width / 2, -reach / 2),
            (width / 2, -reach / 2),
            (narrow / 2, reach / 2),
            (-narrow / 2, reach / 2),
        ]
    )
    return s3d.extrude("key", outline, depth, both=True)
