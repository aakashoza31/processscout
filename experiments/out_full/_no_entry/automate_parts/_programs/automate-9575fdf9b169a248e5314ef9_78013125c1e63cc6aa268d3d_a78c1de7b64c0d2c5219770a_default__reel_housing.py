import math

import sand3d as s3d


def reel_housing_alone():
    b0 = reel_housing_body()
    return s3d.assembly("reel_housing_alone", b0)


def reel_housing_body():
    return s3d.group(
        "reel_housing_body",
        s3d.transform(reel_housing("reel_housing"), x=0, y=0, z=99.95, rx=0, ry=0, rz=0),
    )


def reel_housing(
    name,
    d=199.9,
    length=177.8,
    cavity_d=187.96,
    crown_d=149.86,
    back=25.4,
    bore_d=134.87,
    bore_z=-16,
    ledge_z=34.8,
    bolt_pitch=157.36,
    bolt_z=20.82,
):
    housing = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    shaped_cavity(housing, cavity_d, crown_d, bore_z, ledge_z, length - back)
    rear_bores(housing, bore_d, bore_z, back, bolt_pitch, bolt_z)
    return housing


def shaped_cavity(ob, diameter, crown_d, crown_z, ledge_z, depth):
    radius = diameter / 2
    crown_r = crown_d / 2
    outer_angle = math.degrees(math.asin(ledge_z / radius))
    inner_angle = math.degrees(math.asin((ledge_z - crown_z) / crown_r))
    outer_x = math.sqrt(radius**2 - ledge_z**2)
    inner_x = math.sqrt(crown_r**2 - (ledge_z - crown_z) ** 2)
    profile = s3d.poly(
        [
            (-outer_x, ledge_z),
            s3d.arc(center=(0, 0), r=radius, start=180 - outer_angle, end=360 + outer_angle),
            (inner_x, ledge_z),
            s3d.arc(center=(0, crown_z), r=crown_r, start=inner_angle, end=180 - inner_angle),
            (-outer_x, ledge_z),
        ]
    )
    return s3d.pocket(ob, profile, depth=depth, on=s3d.bbox(ob, "+Y"))


def rear_bores(ob, diameter, z, thickness, pitch, bolt_z):
    rear = s3d.bbox(ob, "-Y")
    s3d.hole(ob, diameter, depth=thickness, on=rear.move(y=z))
    s3d.hole(ob, thickness, depth=thickness, on=s3d.grid(2, 1, pitch, on=rear.move(y=bolt_z)))
    return ob
