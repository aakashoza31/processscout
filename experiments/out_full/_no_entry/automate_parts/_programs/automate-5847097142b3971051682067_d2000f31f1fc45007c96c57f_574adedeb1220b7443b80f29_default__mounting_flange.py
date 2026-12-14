import math

import sand3d as s3d


def mounting_flange_alone():
    b0 = mounting_flange_body()
    return s3d.assembly("mounting_flange_alone", b0)


def mounting_flange_body():
    return s3d.group(
        "mounting_flange_body",
        s3d.transform(mounting_flange("mounting_flange"), x=0, y=0, z=63.51, rx=0, ry=0, rz=0),
    )


def mounting_flange(
    name,
    diameter=116.84,
    thickness=19.05,
    hole_d=8.43,
    hole_radius=51.18,
    bore_d=38.1,
    recess_d=91.69,
    land_d=84.36,
    bevel=0.51,
    rear_land=-8.87,
    recess_depth=1.93,
    centre_y=-0.512,
    bore_y=0.07,
    bore_z=-0.41,
    bore_angle=35,
):
    back = centre_y - thickness / 2
    front = centre_y + thickness / 2
    radius = diameter / 2
    profile = s3d.poly(
        [
            (0, -rear_land),
            (land_d / 2, -rear_land),
            (land_d / 2 + bevel / math.tan(math.radians(70)), -rear_land + bevel),
            (recess_d / 2, -back - recess_depth),
            (recess_d / 2, -back),
            (radius - bevel, -back),
            (radius, -back - bevel),
            (radius, -front + bevel),
            (radius - bevel, -front),
            (0, -front),
        ]
    )
    disk = s3d.revolve(name, profile)
    disk = s3d.transform(disk, rx=90)
    bolt_circle(disk, hole_d, hole_radius, front)
    disk = inclined_bore(disk, bore_d, bore_y, bore_z, bore_angle)
    return disk


def bolt_circle(part, diameter, radius, front):
    frame = s3d.Frame((0, front, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.hole(part, diameter, on=s3d.ring(10, radius, on=frame))


def inclined_bore(part, diameter, y, z, angle):
    part = s3d.transform(part, y=-y, z=-z)
    part = s3d.transform(part, rx=90 + angle)
    s3d.hole(part, diameter)
    part = s3d.transform(part, rx=-90 - angle)
    return s3d.transform(part, y=y, z=z)
