import math

import sand3d as s3d


def lead_screw_alone():
    b0 = lead_screw_body()
    return s3d.assembly("lead_screw_alone", b0)


def lead_screw_body():
    return s3d.group(
        "lead_screw_body",
        s3d.transform(lead_screw("lead_screw"), x=0, y=0, z=130.42, rx=0, ry=0, rz=0),
    )


def lead_screw(name, width=20.18, depth=10, height=260.84):
    eye_d = width
    eye_z = -120.33
    stem_d = 10
    stem_length = 241.98
    stem_z = 9.43
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), depth, both=True), z=eye_z, rx=90)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_length, both=True), z=stem_z)
    return s3d.join(eye, stem)
