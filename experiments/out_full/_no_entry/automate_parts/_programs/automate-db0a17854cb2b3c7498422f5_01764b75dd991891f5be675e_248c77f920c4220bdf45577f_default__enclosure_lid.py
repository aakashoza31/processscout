import math

import sand3d as s3d


def enclosure_lid_alone():
    b0 = enclosure_lid_body()
    return s3d.assembly("enclosure_lid_alone", b0)


def enclosure_lid_body():
    return s3d.group(
        "enclosure_lid_body",
        s3d.transform(enclosure_lid("enclosure_lid"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def enclosure_lid(
    name, w=39, d=54, t=2, bore_d=28, recess_r=20.31, latch_w=9, latch_l=7.5, latch_gap=4
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    underside_recess(plate, bore_d, t)
    latch_recesses(plate, t, recess_r, latch_w, latch_l, latch_gap)
    return plate


def underside_recess(plate, diameter, t):
    s3d.hole(plate, diameter, depth=t / 2, on=s3d.bbox(plate, "-Z"))
    cap = s3d.at(s3d.sphere("central hollow", diameter / 2), z=-diameter / 2 + t / 2)
    s3d.cut(plate, cap)


def latch_recesses(plate, t, r, width, length, gap):
    profile = s3d.poly([(-width / 2, t / 2), (width / 2, 0), (width / 2, t), (-width / 2, t)])
    ramp = s3d.at(
        s3d.extrude("latch ramp", profile, length, both=True), rx=90, x=-(width + gap) / 2
    )
    other = s3d.transform(s3d.copy(ramp), mirror="x")
    ramps = s3d.at(ramp, on=s3d.grid(1, 2, 0, 2 * r).move(x=-(width + gap) / 2), rx=90)
    opposites = s3d.at(other, on=s3d.grid(1, 2, 0, 2 * r).move(x=(width + gap) / 2), rx=90)
    s3d.cut(plate, ramps, opposites)
