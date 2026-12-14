import math

import sand3d as s3d


def lid_alone():
    b0 = lid_body()
    return s3d.assembly("lid_alone", b0)


def lid_body():
    return s3d.group(
        "lid_body",
        s3d.transform(lid("lid"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def lid(
    name,
    w=44.47,
    d=40.66,
    h=13.99,
    radius=11.05,
    bevel=2.54,
    crown=20.32,
    ear_d=3.81,
    ear_length=3.35,
    ear_pitch=22.05,
    bore_d=2.29,
):
    cx = -ear_d / 2
    bottom = -h / 2
    rim_top = h / 2 - 2 * bevel
    body = s3d.at(s3d.extrude(name, s3d.rect(d, d, r=radius), rim_top - bottom), x=cx, z=bottom)
    s3d.chamfer(body, bevel, edges="top")
    trim = s3d.at(
        s3d.box("lower_step", ear_d * 2, d * 2, ear_d), x=cx + d / 2 - bevel + ear_d, z=bottom
    )
    s3d.cut(body, trim)
    cap = s3d.at(
        s3d.extrude("crown", s3d.rect(crown + 4 * bevel, crown + 4 * bevel), 2 * bevel, taper=45),
        x=cx,
        z=rim_top,
    )
    s3d.join(body, cap)
    hinge_ears(body, w / 2 - ear_d / 2, bottom + ear_d / 2, ear_d, ear_length, ear_pitch, bore_d)
    return body


def hinge_ears(body, x, z, diameter, length, pitch, bore):
    frames = s3d.grid(1, 2, 0, pitch).move(x=x, z=z)
    lug = s3d.extrude("ear", s3d.circle(diameter), length, both=True)
    lug = s3d.at(lug, rx=90)
    web = s3d.at(
        s3d.extrude("web", s3d.rect(diameter, length), diameter, both=True), x=-diameter / 2
    )
    s3d.join(lug, web)
    s3d.hole(lug, bore, on=s3d.Frame((0, -length / 2, 0), (0, -1, 0)))
    s3d.join(body, s3d.at(lug, on=frames))
