import math

import sand3d as s3d


def container_lid_wheel_alone():
    b0 = container_lid_wheel_body()
    return s3d.assembly("container_lid_wheel_alone", b0)


def container_lid_wheel_body():
    return s3d.group(
        "container_lid_wheel_body",
        s3d.transform(
            container_lid_wheel("container_lid_wheel"), x=0, y=0, z=14.04, rx=0, ry=0, rz=0
        ),
    )


def container_lid_wheel(
    name,
    diameter=190.63,
    height=28.08,
    plate_t=3,
    handle_r=86.475,
    corner_r=16,
    handle_height=14.5,
    bore_d=10.5,
    boss_d=16.5,
    rib_h=6,
):
    top = 14
    plate_z = top - handle_height
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), plate_t), z=plate_z - plate_t)
    handle = s3d.at(
        s3d.extrude("handle", handle_outline(handle_r, corner_r), handle_height), z=plate_z
    )
    plate = s3d.join(plate, handle)
    tool = s3d.at(
        s3d.extrude(
            "grip opening",
            handle_outline(handle_r - 5, corner_r - 5),
            handle_height + plate_t,
            taper=5,
        ),
        z=plate_z - plate_t,
    )
    plate = s3d.cut(plate, tool)
    boss = s3d.cylinder("small boss", boss_d, 12)
    boss = s3d.hole(boss, bore_d, on=boss.face("top"), depth=11)
    boss = s3d.at(boss, x=76.76, y=20.57, z=plate_z)
    plate = s3d.join(plate, boss)
    plate = underside_ribs(plate, 72.145, 84.545, 2.25, rib_h, plate_z - plate_t)
    hub = s3d.cylinder("hub", 15, 10.5)
    hub = s3d.hole(hub, 9, on=hub.face("bottom"), depth=10.5)
    hub = s3d.at(hub, z=top - height)
    return s3d.join(plate, hub)


def handle_outline(radius, corner):
    cx = -65.42
    cy = 26.22
    bx = -44.85
    by = 14.35
    angle = math.degrees(math.atan2(cy, cx))
    return s3d.poly(
        [
            (bx + corner, by),
            s3d.arc(center=(bx, by), r=corner, start=0, end=60),
            s3d.arc(center=(cx, cy), r=corner, start=60, end=angle),
            s3d.arc(center=(0, 0), r=radius, start=angle, end=360 - angle),
            s3d.arc(center=(cx, -cy), r=corner, start=360 - angle, end=300),
            s3d.arc(center=(bx, -by), r=corner, start=300, end=360),
        ]
    )


def underside_ribs(ob, inner, outer, thickness, depth, z):
    a = s3d.at(
        s3d.extrude(
            "inner rib",
            s3d.stroke(s3d.arc(r=inner + thickness / 2, start=30, end=120), thickness),
            depth,
        ),
        z=z - depth,
    )
    b = s3d.at(
        s3d.extrude(
            "outer rib",
            s3d.stroke(s3d.arc(r=outer + thickness / 2, start=30, end=120), thickness),
            depth,
        ),
        z=z - depth,
    )
    return s3d.join(ob, a, b)
