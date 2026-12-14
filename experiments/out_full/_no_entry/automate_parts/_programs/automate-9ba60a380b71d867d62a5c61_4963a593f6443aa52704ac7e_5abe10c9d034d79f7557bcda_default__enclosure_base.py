import math

import sand3d as s3d


def enclosure_base_alone():
    b0 = enclosure_base_body()
    return s3d.assembly("enclosure_base_alone", b0)


def enclosure_base_body():
    return s3d.group(
        "enclosure_base_body",
        s3d.transform(enclosure_base("enclosure_base"), x=0, y=0, z=63.05, rx=0, ry=0, rz=0),
    )


def enclosure_base(name, w=100.03, d=80.03, h=126.11, wall=6, rim_h=10, neck_h=8, corner=5):
    top = h / 2
    shoulder = top - rim_h - neck_h
    body = ring_wall(name, w, d, wall, corner, h - neck_h - rim_h, -h / 2)
    neck = ring_wall("neck", w - 2 * corner, d - 2 * corner, wall / 2, corner, neck_h, shoulder)
    rim = ring_wall("rim", w - 3, d - 3, wall + 0.5, corner, rim_h, top - rim_h)
    body = s3d.join(body, neck, rim)
    body = inner_shoulder(body, w, d, wall, corner, shoulder)
    body = lower_opening(body, w, d, h, wall)
    return side_holes(body, w, top - 36, 4)


def ring_wall(name, w, d, t, r, height, z):
    ob = s3d.extrude(name, s3d.rect(w, d, r=r), height)
    inner = s3d.extrude("inside", s3d.rect(w - 2 * t, d - 2 * t, r=r), height + 2)
    return s3d.at(s3d.cut(ob, s3d.at(inner, z=-1)), z=z)


def inner_shoulder(ob, w, d, t, r, z):
    outer = s3d.extrude("shoulder", s3d.rect(w, d, r=r), t)
    inner = s3d.loft(
        "taper",
        s3d.station(0, w - 2 * t, d - 2 * t, n=20),
        s3d.station(t, w - 2 * t - 4, d - 2 * t - 4, n=20),
    )
    shoulder = s3d.cut(outer, inner)
    return s3d.join(ob, s3d.at(shoulder, z=z - t))


def lower_opening(ob, w, d, h, t):
    profile = s3d.poly(
        [
            (-d / 2 - 1, -h / 2 - 1),
            (d / 2 + 1, -h / 2 - 1),
            (d / 2 + 1, -h / 2),
            (d / 2, -h / 2),
            (d / 2 - t, -h / 2 + 23),
            (15, -h / 2 + 23),
            (-d / 2 - 1, -h / 2 + 58),
        ]
    )
    tool = s3d.extrude("lower clearance", profile, w + 2, both=True)
    return s3d.cut(ob, s3d.at(tool, rx=90, rz=90))


def side_holes(ob, w, z, diameter):
    frame = s3d.Frame((w / 2, 0, z), normal=(1, 0, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, 36, on=frame))
    return ob
