import math

import sand3d as s3d


def plunger_rod_alone():
    b0 = plunger_rod_body()
    return s3d.assembly("plunger_rod_alone", b0)


def plunger_rod_body():
    return s3d.group(
        "plunger_rod_body",
        s3d.transform(plunger_rod("plunger_rod"), x=0, y=0, z=26.29, rx=0, ry=0, rz=0),
    )


def plunger_rod(name, shaft_d=7.62, shaft_l=48.26, eye_d=5.08, eye_t=2.19, bore_d=2.29):
    stem = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=-2.16)
    eye_center = 23.75
    eye = s3d.at(s3d.box("eye", eye_t, eye_d, eye_d * 0.7), z=eye_center - eye_d * 0.35)
    cap = s3d.at(s3d.cylinder("eye_cap", eye_d, eye_t), ry=90, z=eye_center)
    s3d.join(stem, eye, cap)
    s3d.hole(stem, bore_d, on=s3d.local(stem, 0, 0, eye_center, ry=90))
    return stem
