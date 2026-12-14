import math

import sand3d as s3d


def outer_tube_alone():
    b0 = outer_tube_body()
    return s3d.assembly("outer_tube_alone", b0)


def outer_tube_body():
    return s3d.group(
        "outer_tube_body",
        s3d.transform(outer_tube("outer_tube"), x=0, y=0, z=578.5, rx=0, ry=0, rz=0),
    )


def outer_tube(name, w=75, d=75, length=1157, bore_d=20, bore_l=1100, boss_d=50, boss_h=33):
    body = s3d.extrude(name, s3d.rect(w, d, r=4), length, both=True)
    s3d.hole(body, bore_d, depth=bore_l, on=s3d.bbox(body, "+Z"))
    boss = s3d.at(s3d.cylinder(name + "_boss", boss_d, boss_h), z=542.5)
    s3d.join(body, boss)
    return body
