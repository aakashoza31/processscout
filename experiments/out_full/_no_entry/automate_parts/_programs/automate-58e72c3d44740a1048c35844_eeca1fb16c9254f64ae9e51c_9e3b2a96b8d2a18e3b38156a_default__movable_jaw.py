import math

import sand3d as s3d


def movable_jaw_alone():
    b0 = movable_jaw_body()
    return s3d.assembly("movable_jaw_alone", b0)


def movable_jaw_body():
    return s3d.group(
        "movable_jaw_body",
        s3d.transform(movable_jaw("movable_jaw"), x=0, y=0, z=44.55, rx=0, ry=0, rz=0),
    )


def movable_jaw(name, w=57.15, d=127, h=85.09, t=12.7, boss_d=50.8, bore_d=25.4):
    bottom = -44.48
    top = bottom + h
    rear = -w / 2
    front = w / 2
    root = rear + t
    flange_bottom = bottom + t + 8.89
    flange_top = flange_bottom + t
    axis_z = top - boss_d / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(t, d), top - flange_bottom, both=True),
        x=rear + t / 2,
        z=(flange_bottom + top) / 2,
    )
    frame = s3d.Frame((rear, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    radius = boss_d / 2
    shoulder_y = 48.98
    crown_y = radius * math.cos(math.radians(30))
    crown_z = axis_z + radius / 2
    outline = s3d.poly(
        [
            (-d / 2, flange_bottom),
            (-d / 2, flange_top),
            (-shoulder_y, flange_top),
            (-crown_y, crown_z),
            s3d.arc(center=(0, axis_z), r=radius, start=150, end=30),
            (shoulder_y, flange_top),
            (d / 2, flange_top),
            (d / 2, flange_bottom),
            (bore_d / 2, flange_bottom),
            (bore_d / 2, bottom + t),
            (d / 4, bottom + t),
            (d / 4, bottom),
            (-d / 4, bottom),
            (-d / 4, bottom + t),
            (-bore_d / 2, bottom + t),
            (-bore_d / 2, flange_bottom),
        ]
    )
    web = s3d.extrude("web", outline, w, on=frame)
    s3d.join(plate, web)
    drill_jaw(plate, front, root, axis_z, bore_d, t)
    return plate


def drill_jaw(ob, front, root, axis_z, bore_d, t):
    s3d.hole(ob, bore_d, on=s3d.Frame((front, 0, axis_z), normal=(1, 0, 0)), depth=front - root)
    s3d.hole(
        ob,
        t * 0.8,
        on=s3d.Frame(((front + root) / 2, 0, axis_z + bore_d), normal=(0, 0, 1)),
        depth=bore_d,
    )
