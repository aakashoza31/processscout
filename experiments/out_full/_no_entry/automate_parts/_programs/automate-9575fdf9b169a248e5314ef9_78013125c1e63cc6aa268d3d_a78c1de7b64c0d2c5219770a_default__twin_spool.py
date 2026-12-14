import math

import sand3d as s3d


def twin_spool_alone():
    b0 = twin_spool_body()
    return s3d.assembly("twin_spool_alone", b0)


def twin_spool_body():
    return s3d.group(
        "twin_spool_body",
        s3d.transform(twin_spool("twin_spool"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def twin_spool(
    name, d=88.9, length=203.2, bore_d=31.75, pitch=129.54, neck_d=38.1, neck_length=55.88
):
    flange_length = (length - neck_length) / 2
    flange_offset = pitch / 2
    flange = s3d.at(
        s3d.extrude(name + "_flange", s3d.circle(d), flange_length, both=True), z=flange_offset
    )
    opposite = s3d.transform(s3d.copy(flange), mirror="z")
    neck = s3d.at(s3d.extrude(name + "_neck", s3d.circle(neck_d), neck_length, both=True))
    body = s3d.join(flange, opposite, neck)
    s3d.hole(body, bore_d)
    body = s3d.at(body, rx=90)
    return s3d.transform(body, y=-flange_offset, z=-flange_offset)
