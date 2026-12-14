import math

import sand3d as s3d


def cylinder_housing_alone():
    b0 = cylinder_housing_body()
    return s3d.assembly("cylinder_housing_alone", b0)


def cylinder_housing_body():
    return s3d.group(
        "cylinder_housing_body",
        s3d.transform(cylinder_housing("cylinder_housing"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def cylinder_housing(
    name,
    d=98,
    h=100,
    lip_d=94.8,
    lip_h=1,
    cavity_d=91.2,
    rib_d=39,
    bore_d=30,
    recess_h=30,
    screw_d=4,
    screw_pitch=90,
    screw_depth=10,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h - lip_h), z=-h / 2)
    lip = s3d.at(s3d.cylinder("lip", lip_d, lip_h), z=h / 2 - lip_h)
    body = s3d.join(body, lip)
    body = upper_cavity(body, cavity_d, rib_d, recess_h, h / 2)
    body = s3d.hole(body, bore_d, depth=recess_h, on=s3d.Frame((0, 0, h / 2 - recess_h)))
    body = lower_socket(body, bore_d, recess_h, h / 2)
    body = screw_holes(body, screw_d, screw_pitch, screw_depth, h / 2)
    return body


def upper_cavity(ob, outer_d, inner_d, depth, top):
    outline = s3d.poly(
        [
            s3d.arc(r=outer_d / 2, start=-70, end=70),
            s3d.arc(r=inner_d / 2, start=60, end=120),
            s3d.arc(r=outer_d / 2, start=110, end=250),
            s3d.arc(r=inner_d / 2, start=240, end=300),
        ]
    )
    return s3d.pocket(ob, outline, depth=depth, on=s3d.Frame((0, 0, top)))


def lower_socket(ob, diameter, depth, bottom):
    return s3d.pocket(
        ob, s3d.polygon(6, diameter), depth=depth, on=s3d.Frame((0, 0, -bottom), normal=(0, 0, -1))
    )


def screw_holes(ob, diameter, pitch, depth, top):
    return s3d.hole(
        ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, top)))
    )
