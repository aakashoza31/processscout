import math

import sand3d as s3d


def razor_blade_alone():
    b0 = razor_blade_body()
    return s3d.assembly("razor_blade_alone", b0)


def razor_blade_body():
    return s3d.group(
        "razor_blade_body",
        s3d.transform(razor_blade("razor_blade"), x=0, y=0, z=9.8, rx=0, ry=0, rz=0),
    )


def razor_blade(name, w=39.7, h=19.6, t=1):
    blade = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    slot = s3d.at(s3d.extrude("slot_tool", s3d.slot(6.3, 2.4), t + 2, both=True), rx=90)
    blade = s3d.cut(blade, s3d.at(slot, z=1.07))
    notch = s3d.at(s3d.extrude("notch_tool", s3d.circle(2.7), t + 2, both=True), rx=90)
    blade = s3d.cut(
        blade, s3d.at(notch, x=w / 2, z=1.07), s3d.at(s3d.copy(notch), x=-w / 2, z=1.07)
    )
    return blade
