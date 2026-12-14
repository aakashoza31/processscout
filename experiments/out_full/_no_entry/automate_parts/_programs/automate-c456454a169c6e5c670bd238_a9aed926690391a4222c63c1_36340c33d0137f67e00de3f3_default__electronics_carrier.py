import math

import sand3d as s3d


def electronics_carrier_alone():
    b0 = electronics_carrier_body()
    return s3d.assembly("electronics_carrier_alone", b0)


def electronics_carrier_body():
    return s3d.group(
        "electronics_carrier_body",
        s3d.transform(
            electronics_carrier("electronics_carrier"), x=0, y=0, z=16.4, rx=0, ry=0, rz=0
        ),
    )


def electronics_carrier(
    name,
    w=64.2,
    d=80,
    h=32.8,
    floor_t=2,
    wall=3.18,
    opening=40,
    rail_pitch=19.68,
    latch_w=18.2,
    latch_r=3,
    bore_d=2,
):
    z0 = -h / 2
    ledge = -0.9
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=3.6), floor_t), z=z0)
    left = carrier_side("left", d, h, wall, opening, z0 + floor_t, -w / 2)
    right = carrier_side("right", d, h, wall, opening, ledge, w / 2 - wall)
    end = s3d.at(s3d.extrude("end", s3d.rect(w, wall), ledge - z0), y=d / 2 - wall / 2, z=z0)
    front = s3d.at(s3d.extrude("front", s3d.rect(w, wall), ledge - z0), y=-d / 2 + wall / 2, z=z0)
    s3d.join(base, left, right, end, front)
    trim = s3d.at(s3d.extrude("tower_trim", s3d.rect(w + 2, 4.15), h), y=-d / 2 + 4.15 / 2, z=ledge)
    s3d.cut(base, trim)
    foot = s3d.extrude("foot", s3d.rect(w - 2 * wall, 2), 2.8)
    feet = s3d.at(foot, on=s3d.grid(1, 2, 0, d - 2 * wall - 2), z=z0 + floor_t)
    s3d.join(base, feet)
    add_latch(base, latch_w, latch_r, wall, d, ledge)
    add_rails(base, rail_pitch, d - 10, floor_t, z0, rise=2.8)
    floor_slots(base, w, d, floor_t, z0)
    s3d.pocket(base, s3d.rect(1.1, 10), depth=floor_t, on=s3d.Frame((-w / 2 + 4, 0, z0 + floor_t)))
    s3d.hole(base, bore_d, on=s3d.Frame((w / 2 - wall / 2, d / 2, 0.3), (0, 1, 0)))
    return base


def carrier_side(name, d, h, t, opening, low, x):
    r = 3
    outline = s3d.poly(
        [
            (-d / 2, -h / 2),
            (d / 2, -h / 2),
            (d / 2, h / 2),
            (opening / 2, h / 2),
            (opening / 2, low + r),
            s3d.tangent_arc((opening / 2 - r, low)),
            (-opening / 2 + r, low),
            s3d.tangent_arc((-opening / 2, low + r)),
            (-opening / 2, h / 2),
            (-d / 2, h / 2),
        ]
    )
    return s3d.extrude(name, outline, t, on=s3d.Frame((x, 0, 0), (1, 0, 0), (0, 0, 1)))


def add_latch(ob, width, r, t, d, z):
    a = width / 2
    outline = s3d.poly(
        [
            (-a - r, z),
            (a + r, z),
            s3d.arc(center=(a + r, z + r), r=r, start=270, end=180),
            (a, z + 4),
            s3d.arc(center=(a - r, z + 4), r=r, start=0, end=90),
            (-a + r, z + 7),
            s3d.arc(center=(-a + r, z + 4), r=r, start=90, end=180),
            (-a, z + r),
            s3d.arc(center=(-a - r, z + r), r=r, start=0, end=-90),
        ]
    )
    latch = s3d.extrude(
        "latch", outline, t, on=s3d.Frame((0, -d / 2 + t, 0), (0, -1, 0), (0, 0, 1))
    )
    s3d.hole(latch, 2 * r, on=s3d.Frame((0, -d / 2, z + 7), (0, -1, 0)))
    return s3d.join(ob, latch)


def add_rails(ob, pitch, length, t, z, rise):
    profile = s3d.poly(
        [(-t, 0), (t, 0), (t / 2, rise / 2), (t / 2, rise), (-t / 2, rise), (-t / 2, rise / 2)]
    )
    rail = s3d.extrude("rail", profile, length, both=True)
    rail = s3d.at(rail, rx=90, z=z + t, on=s3d.grid(2, 1, pitch))
    return s3d.join(ob, rail)


def floor_slots(ob, w, d, t, z):
    frames = s3d.grid(nx=3, ny=2, px=(w - 25) / 2, py=d - 34, on=s3d.Frame((0, 0, z + t)))
    s3d.pocket(ob, s3d.rect(8, 2.6), depth=t, on=frames)
    cross = s3d.extrude("cross", s3d.rect(2.6, 8), t * 2)
    s3d.cut(ob, s3d.at(cross, on=s3d.grid(2, 1, w - 25), y=-d / 2 + 17, z=z - t / 2))
    s3d.pocket(ob, s3d.rect(2.6, 8), depth=t, on=s3d.Frame((0, d / 2 - 17, z + t)))
    return ob
