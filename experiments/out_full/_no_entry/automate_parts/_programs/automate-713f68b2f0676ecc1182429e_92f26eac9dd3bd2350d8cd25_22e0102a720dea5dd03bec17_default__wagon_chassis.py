import math

import sand3d as s3d


def wagon_chassis_alone():
    b0 = wagon_chassis_body()
    return s3d.assembly("wagon_chassis_alone", b0)


def wagon_chassis_body():
    return s3d.group(
        "wagon_chassis_body",
        s3d.transform(wagon_chassis("wagon_chassis"), x=0, y=0, z=14.48, rx=0, ry=0, rz=0),
    )


def wagon_chassis(
    name,
    length=150,
    width=20,
    height=20,
    slope=0.14,
    axis_z=-4.95,
    bottom=-10.21,
    end_radius=5,
    bore_d=10,
    bore_start=25,
    bore_z=2.23,
    axle_d=4.5,
    rear_axle=-45.24,
    front_axle=47.3,
):
    radius = width / 2
    profile = s3d.poly(
        [
            (height * 2, -radius),
            (0, -radius),
            s3d.arc(center=(0, 0), r=radius, start=270, end=90),
            (height * 2, radius),
        ]
    )
    chassis = s3d.at(
        s3d.extrude(name, profile, length * 2, both=True),
        ry=90 - math.degrees(math.asin(slope)),
        z=axis_z,
    )
    envelope = s3d.extrude("envelope", s3d.rect(length, width, r=end_radius), height)
    envelope = s3d.fillet(envelope, end_radius, edges="top")
    envelope = s3d.at(envelope, z=bottom)
    chassis = s3d.intersect(chassis, envelope)
    chassis = axle_bore(chassis, axle_d, rear_axle, -6.31)
    chassis = axle_bore(chassis, axle_d, front_axle, -6.11)
    bore_length = length / 2 - bore_start
    s3d.hole(
        chassis,
        bore_d,
        on=s3d.Frame((bore_start + bore_length / 2, 0, bore_z), normal=(1, 0, 0)),
        depth=bore_length,
    )
    return chassis


def axle_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
