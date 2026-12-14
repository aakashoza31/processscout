import math

import sand3d as s3d


def clevis_yoke_alone():
    b0 = clevis_yoke_body()
    return s3d.assembly("clevis_yoke_alone", b0)


def clevis_yoke_body():
    return s3d.group(
        "clevis_yoke_body",
        s3d.transform(clevis_yoke("clevis_yoke"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def clevis_yoke(name, w=15, d=10, h=18, bore_d=6, pitch=12.5, cross_d=2, base_h=8):
    bottom = -h / 2
    floor = bottom + base_h
    axis_z = h / 2 - d / 2
    ear_t = w - pitch
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h), z=bottom)
    ear = rounded_ear("ear", ear_t, d, axis_z - floor)
    ear = s3d.at(ear, x=pitch / 2, z=floor)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    base = s3d.join(base, ear, twin)
    base = pin_bore(base, bore_d, axis_z)
    return cross_drill(base, cross_d, bottom + base_h / 2)


def rounded_ear(name, thickness, diameter, stem_h):
    stem = s3d.extrude(name, s3d.rect(thickness, diameter), stem_h)
    cap = s3d.at(s3d.extrude("crown", s3d.circle(diameter), thickness, both=True), ry=90, z=stem_h)
    return s3d.join(stem, cap)


def pin_bore(ob, diameter, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height), normal=(1, 0, 0)))


def cross_drill(ob, diameter, height):
    ob = s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, height)))
