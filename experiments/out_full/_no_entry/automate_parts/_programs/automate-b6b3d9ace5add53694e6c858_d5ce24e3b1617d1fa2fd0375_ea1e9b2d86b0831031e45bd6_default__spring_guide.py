import math

import sand3d as s3d


def spring_guide_alone():
    b0 = spring_guide_body()
    return s3d.assembly("spring_guide_alone", b0)


def spring_guide_body():
    return s3d.group(
        "spring_guide_body",
        s3d.transform(spring_guide("spring_guide"), x=0, y=0, z=26.5, rx=0, ry=0, rz=0),
    )


def spring_guide(name, body_d=22, body_l=23, collar_d=29.96, collar_l=10, stem_d=10, stem_l=18):
    body = s3d.extrude("body", s3d.circle(body_d), body_l, both=True)
    body = s3d.at(body, z=-13)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), z=3.5)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=17.5)
    taper = s3d.at(s3d.cone("taper", 18, 2, d2=body_d), z=-26.5)
    return s3d.join(body, collar, stem, taper)
