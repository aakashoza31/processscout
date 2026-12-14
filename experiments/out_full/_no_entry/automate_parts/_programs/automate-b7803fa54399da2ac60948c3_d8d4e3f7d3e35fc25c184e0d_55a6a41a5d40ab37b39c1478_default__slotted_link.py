import math

import sand3d as s3d


def slotted_link_alone():
    b0 = slotted_link_body()
    return s3d.assembly("slotted_link_alone", b0)


def slotted_link_body():
    return s3d.group(
        "slotted_link_body",
        s3d.transform(slotted_link("slotted_link"), x=0, y=0, z=55.45, rx=0, ry=0, rz=0),
    )


def slotted_link(
    name, width=20.32, thickness=2.54, height=110.89, crown_z=41.08, neck_z=-32.58, eye_z=-45.28
):
    u = thickness
    half = width / 2
    tip_angle = math.degrees(math.acos(1 / 3))
    outline = s3d.poly(
        [
            (half, neck_z),
            (half, crown_z),
            s3d.arc(center=(-2 * u, crown_z), r=6 * u, start=0, end=tip_angle),
            s3d.arc(center=(2 * u, crown_z), r=6 * u, start=180 - tip_angle, end=180),
            (-half, neck_z),
            (-2.5 * u, neck_z),
            s3d.arc(center=(-2.5 * u, neck_z - u), r=u, start=90, end=-90),
            s3d.arc(center=(-2 * u, eye_z + u), r=2 * u, start=90, end=180),
            (-half, eye_z - u),
            s3d.arc(center=(-2 * u, eye_z - u), r=2 * u, start=180, end=270),
            (-1.5 * u, eye_z - 3 * u),
            s3d.arc(center=(-1.5 * u, -height / 2), r=u, start=90, end=0),
            (0.5 * u, -height / 2),
            s3d.arc(center=(1.5 * u, -height / 2), r=u, start=180, end=90),
            (2 * u, eye_z - 3 * u),
            s3d.arc(center=(2 * u, eye_z - u), r=2 * u, start=270, end=360),
            (half, eye_z + u),
            s3d.arc(center=(2 * u, eye_z + u), r=2 * u, start=0, end=90),
            s3d.arc(center=(2.5 * u, neck_z - u), r=u, start=270, end=90),
            (half, neck_z),
        ]
    )
    plate = s3d.extrude(name, outline, u, both=True)
    plate = cut_slots(plate, u, crown_z, neck_z)
    plate = drill_eyes(plate, u, eye_z)
    return s3d.at(plate, rx=90)


def cut_slots(plate, u, top, bottom):
    r = 4 * u
    a = math.degrees(math.acos(3 / 4))
    b = math.degrees(math.acos(1 / 4))
    profile = s3d.poly(
        [
            (u, bottom + math.sqrt(r * r - u * u)),
            s3d.arc(center=(0, bottom), r=r, start=b, end=a),
            (3 * u, top - math.sqrt(r * r - (3 * u) ** 2)),
            s3d.arc(center=(0, top), r=r, start=-a, end=-b),
        ]
    )
    tool = s3d.extrude("slot", profile, 2 * u, both=True)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(plate, tool, twin)


def drill_eyes(plate, u, eye_z):
    frames = s3d.grid(2, 1, 4 * u, on=s3d.Frame((0, eye_z, 0)))
    return s3d.hole(plate, 3 * u, on=frames)
