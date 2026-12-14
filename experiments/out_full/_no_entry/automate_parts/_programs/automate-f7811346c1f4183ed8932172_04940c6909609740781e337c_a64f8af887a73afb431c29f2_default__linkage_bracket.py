import math

import sand3d as s3d


def linkage_bracket_alone():
    b0 = linkage_bracket_body()
    return s3d.assembly("linkage_bracket_alone", b0)


def linkage_bracket_body():
    return s3d.group(
        "linkage_bracket_body",
        s3d.transform(linkage_bracket("linkage_bracket"), x=0, y=0, z=110, rx=0, ry=0, rz=0),
    )


def linkage_bracket(
    name,
    w=229.74,
    depth=55,
    h=220,
    lug_d=30,
    bore_d=20,
    big_bore=40,
    boss_d=60,
    cheek=15,
    bridge_bottom=55,
    eye_z=-0.08,
    bottom_z=-80,
):
    end_x = (w - lug_d) / 2
    half = make_cheek(name, end_x, eye_z, bottom_z, lug_d, boss_d, cheek, h)
    half = s3d.at(half, y=-(depth - cheek) / 2)
    other = s3d.transform(s3d.copy(half), mirror="y")
    ob = s3d.join(half, other)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(lug_d, depth), h / 2 - bridge_bottom), z=bridge_bottom
    )
    ob = s3d.join(ob, bridge)
    ob = s3d.hole(ob, bore_d, on=s3d.Frame((0, 0, (bridge_bottom + h / 2) / 2), normal=(1, 0, 0)))
    return ob


def make_cheek(name, end_x, eye_z, bottom_z, lug_d, boss_d, thickness, height):
    r = lug_d / 2
    rb = boss_d / 2
    a = math.radians(30)
    lower = math.atan2(eye_z - bottom_z, end_x) - math.acos(
        (rb - r) / math.hypot(end_x, eye_z - bottom_z)
    )
    bx = rb * math.cos(lower)
    bz = bottom_z + rb * math.sin(lower)
    ex = end_x + r * math.cos(lower)
    ez = eye_z + r * math.sin(lower)
    tx = end_x - r * math.sin(a)
    tz = eye_z + r * math.cos(a)
    neck = tz - (tx - r) * math.tan(a)
    profile = s3d.poly(
        [
            (-r, height / 2),
            (r, height / 2),
            (r, neck),
            (tx, tz),
            s3d.arc(center=(end_x, eye_z), r=r, start=120, end=math.degrees(lower)),
            (bx, bz),
            s3d.arc(
                center=(0, bottom_z),
                r=rb,
                start=math.degrees(lower),
                end=-180 - math.degrees(lower),
            ),
            (-ex, ez),
            s3d.arc(center=(-end_x, eye_z), r=r, start=-180 - math.degrees(lower), end=-300),
            (-r, neck),
        ]
    )
    ob = s3d.extrude(name, profile, thickness, both=True)
    ob = s3d.hole(ob, lug_d * 2 / 3, on=s3d.grid(2, 1, end_x * 2).move(y=eye_z))
    ob = s3d.hole(ob, boss_d * 2 / 3, on=(0, bottom_z))
    return s3d.at(ob, rx=90)
