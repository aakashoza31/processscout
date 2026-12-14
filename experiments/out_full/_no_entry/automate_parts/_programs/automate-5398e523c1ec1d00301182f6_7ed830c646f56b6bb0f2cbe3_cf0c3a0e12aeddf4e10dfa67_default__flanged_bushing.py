import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def flanged_bushing(
    name, bore_d=5.59, bore_len=11.94, barrel_d=19.05, barrel_len=20.32, stem_d=12.95, stem_len=12.7
):
    barrel = s3d.at(
        s3d.extrude("barrel", s3d.circle(barrel_d), barrel_len, both=True), rx=90, y=-5.71
    )
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_len, both=True), rx=90, y=9.52)
    part = s3d.join(barrel, stem)
    main_bore = s3d.at(s3d.extrude("main_bore", s3d.circle(8.13), 19.81, both=True), rx=90, y=-5.97)
    offset_bore = s3d.at(
        s3d.extrude("offset_bore", s3d.circle(7.92), 20.32, both=True), rx=90, x=1, y=-5.71, z=-2.61
    )
    end_bore = s3d.at(
        s3d.extrude("end_bore", s3d.circle(bore_d), bore_len, both=True), rx=90, y=9.91
    )
    s3d.cut(part, main_bore, offset_bore, end_bore)
    return part
