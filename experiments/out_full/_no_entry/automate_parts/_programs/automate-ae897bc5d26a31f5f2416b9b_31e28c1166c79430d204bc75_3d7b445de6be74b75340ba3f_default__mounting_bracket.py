import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=13.69, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=50,
    d=32.98,
    h=27.38,
    plate_h=20,
    thickness=10,
    ear_d=17.06,
    ear_t=8,
    ear_pitch=22,
    boss_d=5,
    boss_length=1.8,
    bore_d=3,
    mounting_d=4,
    chamfer=1,
):
    front = d / 2
    root = front - thickness
    bottom = -h / 2
    top = bottom + plate_h
    cy = -d / 2 + ear_d / 2
    cz = h / 2 - ear_d / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, plate_h, chamfer=chamfer), thickness, both=True),
        rx=90,
        y=front - thickness / 2,
        z=bottom + plate_h / 2,
    )
    mounting_holes(plate, mounting_d, w - thickness, front, bottom + plate_h / 2, thickness)
    ear = bracket_ear(ear_t, ear_d / 2, root, bottom, top, cy, cz, ear_pitch / 2)
    boss = s3d.extrude(
        "boss",
        s3d.circle(boss_d),
        boss_length,
        on=s3d.Frame((ear_pitch / 2 - ear_t / 2 - boss_length, cy, cz), normal=(1, 0, 0)),
    )
    ear = s3d.join(ear, boss)
    s3d.hole(
        ear,
        bore_d,
        on=s3d.Frame((ear_pitch / 2 + ear_t / 2, cy, cz), normal=(1, 0, 0)),
        depth=ear_t + boss_length,
    )
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(plate, ear, twin)


def mounting_holes(ob, diameter, pitch, front, z, thickness):
    frame = s3d.Frame((0, front - thickness, z), normal=(0, -1, 0))
    return s3d.hole(
        ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=thickness, csk=(diameter * 2, 90)
    )


def bracket_ear(t, r, root, bottom, top, cy, cz, x):
    start = 60
    end = 250
    a = math.radians(start)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (root, top),
            (cy + r * math.cos(a), cz + r * math.sin(a)),
            s3d.arc(center=(cy, cz), r=r, start=start, end=end),
            (root, bottom),
        ]
    )
    return s3d.extrude("ear", profile, t, on=s3d.Frame((x - t / 2, 0, 0), normal=(1, 0, 0)))
