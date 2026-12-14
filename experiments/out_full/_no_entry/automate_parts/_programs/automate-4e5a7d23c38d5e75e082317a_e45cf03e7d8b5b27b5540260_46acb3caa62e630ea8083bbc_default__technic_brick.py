import math

import sand3d as s3d


def technic_brick_alone():
    b0 = technic_brick_body()
    return s3d.assembly("technic_brick_alone", b0)


def technic_brick_body():
    return s3d.group(
        "technic_brick_body",
        s3d.transform(technic_brick("technic_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def technic_brick(
    name,
    w=7.8,
    l=46.8,
    h=11.4,
    stud_h=1.8,
    wall=1.4,
    stud_d=4.8,
    stud_bore=3.6,
    bore_d=5.4,
    sleeve_d=7,
    rim_d=6.4,
    rim_depth=0.4,
    support_d=2.8,
    support_h=2.39,
):
    top = h / 2 - stud_h
    bottom = -h / 2
    axis_z = top - w / 2 - rim_depth / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, l), h - stud_h, both=True), z=-stud_h / 2)
    body = s3d.shell(body, wall, open="bottom")
    sleeves = s3d.at(
        s3d.extrude("sleeve", s3d.circle(sleeve_d), w - 2 * wall, both=True),
        ry=90,
        on=s3d.grid(1, 5, 0, w).move(z=axis_z),
    )
    supports = s3d.at(
        s3d.cylinder("support", support_d, support_h), on=s3d.grid(1, 5, 0, w).move(z=bottom)
    )
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(1, 6, 0, w).move(z=top))
    body = s3d.join(body, sleeves, supports, studs)
    body = transverse_bores(body, w, bore_d, rim_d, rim_depth, axis_z)
    body = stud_holes(body, w, stud_bore, stud_h, h / 2)
    return body


def transverse_bores(body, pitch, diameter, rim_d, rim_depth, z):
    side = s3d.Frame((pitch / 2, 0, z), normal=(1, 0, 0), up=(0, 0, 1))
    body = s3d.hole(body, diameter, on=s3d.grid(5, 1, pitch, 0, on=side), cbore=(rim_d, rim_depth))
    reverse = s3d.Frame((-pitch / 2, 0, z), normal=(-1, 0, 0), up=(0, 0, 1))
    return s3d.hole(body, rim_d, on=s3d.grid(5, 1, pitch, 0, on=reverse), depth=rim_depth)


def stud_holes(body, pitch, diameter, depth, top):
    return s3d.hole(body, diameter, depth=depth, on=s3d.grid(1, 6, 0, pitch).move(z=top))
