import math

import sand3d as s3d


def support_cheek_alone():
    b0 = support_cheek_body()
    return s3d.assembly("support_cheek_alone", b0)


def support_cheek_body():
    return s3d.group(
        "support_cheek_body",
        s3d.transform(support_cheek("support_cheek"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def support_cheek(
    name,
    w=90,
    d=90,
    t=15,
    opening_w=40,
    opening_l=60,
    tongue_w=10,
    tongue_t=5,
    bore_d=24,
    bore_y=-23,
    screw_d=5,
    screw_depth=7.5,
    screw_y=8.26,
    screw_pitch=31.65,
    screw_z=-0.11,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    mouth = s3d.at(
        s3d.extrude("opening", s3d.rect(opening_w, opening_l), t, both=True), y=(d - opening_l) / 2
    )
    s3d.cut(plate, mouth)
    s3d.hole(plate, bore_d, on=(0, bore_y))
    rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y, screw_z)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y + screw_pitch, 0)
    return plate


def rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d):
    relief = s3d.extrude("rail relief", s3d.rect(tongue_w, opening_l), (t - tongue_t) / 2)
    relief = s3d.at(relief, x=(opening_w + tongue_w) / 2, y=(d - opening_l) / 2, z=tongue_t / 2)
    bottom = s3d.transform(s3d.copy(relief), mirror="z")
    opposite = s3d.transform(s3d.copy(relief), mirror="x")
    opposite_bottom = s3d.transform(s3d.copy(bottom), mirror="x")
    s3d.cut(plate, relief, bottom, opposite, opposite_bottom)


def side_bore(plate, diameter, depth, x, y, z):
    s3d.hole(plate, diameter, depth=depth, on=s3d.Frame((x, y, z), normal=(1, 0, 0)))
