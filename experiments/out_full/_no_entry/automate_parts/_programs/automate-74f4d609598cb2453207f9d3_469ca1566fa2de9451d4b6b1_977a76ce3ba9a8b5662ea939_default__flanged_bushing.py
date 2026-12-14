import math

import sand3d as s3d


def flanged_bushing_alone():
    b0 = flanged_bushing_body()
    return s3d.assembly("flanged_bushing_alone", b0)


def flanged_bushing_body():
    return s3d.group(
        "flanged_bushing_body",
        s3d.transform(flanged_bushing("flanged_bushing"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def flanged_bushing(name, bore_d=17.33, body_d=43, body_h=11.95, flange_d=50.1, flange_h=2.05):
    total_h = body_h + flange_h
    flange_z = -total_h / 2
    body_z = flange_z + flange_h
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=flange_z)
    body = s3d.at(s3d.cylinder("body", body_d, body_h), z=body_z)
    part = s3d.join(flange, body)
    part = s3d.hole(part, bore_d)
    return part
