import math

import sand3d as s3d


def pointed_probe_alone():
    b0 = pointed_probe_body()
    return s3d.assembly("pointed_probe_alone", b0)


def pointed_probe_body():
    return s3d.group(
        "pointed_probe_body",
        s3d.transform(pointed_probe("pointed_probe"), x=0, y=0, z=12.82, rx=0, ry=0, rz=0),
    )


def pointed_probe(name, body_d=15.85, body_h=19.47, shaft_d=6.35, shaft_h=6.17, bore_d=2.26):
    bottom = -(body_h + shaft_h) / 2
    cone_base = bottom + shaft_h
    cone = s3d.at(s3d.cone("taper", body_d, body_h, d2=0), z=cone_base)
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=bottom + shaft_h / 2
    )
    probe = s3d.join(cone, shaft)
    s3d.hole(probe, bore_d, depth=14.61, on=s3d.bbox(probe, "-Z"))
    drill = s3d.at(s3d.cone("drill_point", bore_d, bore_d / 2, d2=0), z=2.12)
    return s3d.cut(probe, drill)
