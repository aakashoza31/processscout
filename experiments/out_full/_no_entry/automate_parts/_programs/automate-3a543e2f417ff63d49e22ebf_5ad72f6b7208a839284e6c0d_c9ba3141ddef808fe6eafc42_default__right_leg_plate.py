import math

import sand3d as s3d


def right_leg_plate_alone():
    b0 = right_leg_plate_body()
    return s3d.assembly("right_leg_plate_alone", b0)


def right_leg_plate_body():
    return s3d.group(
        "right_leg_plate_body",
        s3d.transform(right_leg_plate("right_leg_plate"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def right_leg_plate(
    name,
    width=20.32,
    height=19.05,
    slope=10,
    back_y=-1.0927,
    bore_d=6.76,
    bore_y=-0.72,
    bore_z=-1.75,
):
    depth = height * math.tan(math.radians(slope))
    outline = s3d.poly([(back_y, -height / 2), (back_y + depth, height / 2), (back_y, height / 2)])
    plate = s3d.extrude(
        name, outline, width, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    return drill_bore(plate, bore_d, bore_y, bore_z, slope, height)


def drill_bore(plate, diameter, y, z, slope, clearance):
    angle = math.radians(slope)
    normal = (0, -math.cos(angle), math.sin(angle))
    entry = (0, y + normal[1] * clearance, z + normal[2] * clearance)
    return s3d.hole(plate, diameter, on=s3d.Frame(entry, normal=normal))
