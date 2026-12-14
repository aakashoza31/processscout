import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=30.5, rx=0, ry=0, rz=0),
    )


def part_b(name, w=89, d=28, h=61, rail=3, foot=2.5, boss_d=6, bore_d=2.5, pitch_x=58, pitch_z=49):
    bottom = -h / 2
    top = h / 2
    outer_w = w - 2 * foot + 1
    left = -w / 2 + foot + rail / 2
    right = -left
    low = bottom + foot + boss_d
    high = low + pitch_z
    cx = right - boss_d / 2 - pitch_x / 2
    cz = (low + high) / 2
    frame = s3d.at(
        s3d.extrude(name, s3d.rect(outer_w, h - foot, r=rail), rail, both=True),
        y=d / 2 - rail / 2,
        z=foot / 2,
        rx=90,
    )
    opening = s3d.at(
        s3d.extrude(
            "opening", s3d.rect(outer_w - 2 * rail, h - foot - rail - boss_d), d, both=True
        ),
        y=d / 2 - rail / 2,
        z=(bottom + foot + boss_d + top - rail) / 2,
        rx=90,
    )
    s3d.cut(frame, opening)
    braces = truss_diagonal(
        (cx - pitch_x / 2, low), (cx + pitch_x / 2, high), rail, rail, d / 2 - rail / 2
    )
    other = truss_diagonal(
        (cx - pitch_x / 2, high), (cx + pitch_x / 2, low), rail, rail, d / 2 - rail / 2
    )
    wing = truss_diagonal((left, cz), (cx - pitch_x / 2, high), rail, rail, d / 2 - rail / 2)
    wing2 = truss_diagonal((left, cz), (cx - pitch_x / 2, low), rail, rail, d / 2 - rail / 2)
    s3d.join(frame, braces, other, wing, wing2)
    mounts = s3d.grid(
        2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2 - rail / 2, cz), normal=(0, -1, 0))
    )
    disks = s3d.at(s3d.extrude("pads", s3d.circle(2 * boss_d), rail, both=True), on=mounts)
    s3d.join(frame, disks)
    clip = s3d.at(
        s3d.extrude("trim", s3d.rect(outer_w, h - foot, r=rail), d, both=True),
        y=0,
        z=foot / 2,
        rx=90,
    )
    s3d.intersect(frame, clip)
    pins = s3d.grid(
        2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2 - rail - foot, cz), normal=(0, -1, 0))
    )
    s3d.join(frame, s3d.at(s3d.extrude("boss", s3d.circle(boss_d), 2 * foot, both=True), on=pins))
    s3d.hole(
        frame,
        bore_d,
        on=s3d.grid(2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2, cz), normal=(0, 1, 0))),
    )
    base = base_lattice(w, d, foot, rail, bottom)
    return s3d.join(frame, base)


def truss_diagonal(a, b, width, depth, y):
    dx, dz = b[0] - a[0], b[1] - a[1]
    return s3d.at(
        s3d.extrude("brace", s3d.rect(width, depth), math.hypot(dx, dz), both=True),
        x=(a[0] + b[0]) / 2,
        y=y,
        z=(a[1] + b[1]) / 2,
        ry=math.degrees(math.atan2(dx, dz)),
    )


def base_lattice(w, d, t, rail, z):
    base = s3d.at(s3d.extrude("foot", s3d.rect(w, d), t), z=z)
    s3d.pocket(base, s3d.rect(w - 8, d - 4), on=base.face("top"))
    upper = s3d.at(s3d.extrude("rim", s3d.rect(w - 4, d), t), z=z + t)
    s3d.pocket(upper, s3d.rect(w - 8, d - 7), on=upper.face("top").move(y=-rail / 2))
    length = math.hypot(w - 8, d - 7)
    diagonal = s3d.at(
        s3d.extrude("base cross", s3d.rect(length, rail), rail),
        y=-rail / 2,
        z=z,
        rz=math.degrees(math.atan2(d - 7, w - 8)),
    )
    twin = s3d.transform(s3d.copy(diagonal), mirror="x")
    return s3d.join(base, upper, diagonal, twin)
