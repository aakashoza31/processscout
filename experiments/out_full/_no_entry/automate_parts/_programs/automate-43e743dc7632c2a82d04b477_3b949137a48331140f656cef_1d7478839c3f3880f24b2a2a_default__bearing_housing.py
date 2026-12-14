import math

import sand3d as s3d


def bearing_housing_alone():
    b0 = bearing_housing_body()
    return s3d.assembly("bearing_housing_alone", b0)


def bearing_housing_body():
    return s3d.group(
        "bearing_housing_body",
        s3d.transform(bearing_housing("bearing_housing"), x=0, y=0, z=57.5, rx=0, ry=0, rz=0),
    )


def bearing_housing(
    name,
    d=115,
    length=65,
    bore=50,
    rear_bore=33,
    middle_bore=40,
    lip_bore=60,
    rear_depth=11,
    middle_depth=7,
    lip_depth=2,
    bolt_d=10.3,
    bolt_radius=40,
    bolt_depth=28.88,
    radial_d=10,
    radial_y=-12.5,
    radial_depth=14,
    flat_z=50,
    flat_depth=10,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    body = axial_bores(
        body, length, bore, rear_bore, middle_bore, lip_bore, rear_depth, middle_depth, lip_depth
    )
    front = s3d.Frame((0, length / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
    body = s3d.hole(body, bolt_d, depth=bolt_depth, on=s3d.ring(4, bolt_radius, start=45, on=front))
    body = radial_drills(body, d, radial_d, radial_y, radial_depth)
    flat = s3d.at(
        s3d.box("flat", d, flat_depth, d / 2 - flat_z), y=(length - flat_depth) / 2, z=flat_z
    )
    body = s3d.cut(body, flat, s3d.transform(s3d.copy(flat), mirror="z"))
    return body


def axial_bores(
    body, length, bore, rear_bore, middle_bore, lip_bore, rear_depth, middle_depth, lip_depth
):
    rear = s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0))
    front = s3d.Frame((0, length / 2, 0), normal=(0, 1, 0))
    body = s3d.hole(body, rear_bore, on=rear)
    body = s3d.hole(body, middle_bore, depth=length - rear_depth, on=front)
    body = s3d.hole(body, bore, depth=length - rear_depth - middle_depth, on=front)
    return s3d.hole(body, lip_bore, depth=lip_depth, on=front, csk=(lip_bore + 1, 90))


def radial_drills(body, d, drill_d, y, depth):
    axis = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    frames = s3d.ring(4, d / 2, on=axis).turn(ry=90)
    return s3d.hole(body, drill_d, depth=depth, on=frames)
