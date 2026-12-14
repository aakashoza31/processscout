import math

import sand3d as s3d


def rotor_alone():
    b0 = rotor_body()
    return s3d.assembly("rotor_alone", b0)


def rotor_body():
    return s3d.group(
        "rotor_body",
        s3d.transform(rotor("rotor"), x=0, y=0, z=1.45, rx=0, ry=0, rz=0),
    )


def rotor(name, d=5, h=2.9, bore_d=4):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d)
    cap_cylinder = s3d.extrude("cap", s3d.circle(bore_d), h, both=True)
    cap_clip = s3d.extrude("cap_clip", s3d.rect(d, d), h, both=True)
    cap_clip = s3d.at(cap_clip, y=1 + d / 2)
    cap = s3d.intersect(cap_cylinder, cap_clip)
    s3d.join(body, cap)
    return body
