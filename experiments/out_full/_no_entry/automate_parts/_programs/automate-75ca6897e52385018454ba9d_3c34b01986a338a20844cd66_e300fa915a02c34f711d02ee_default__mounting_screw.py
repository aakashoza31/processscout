import math

import sand3d as s3d


def mounting_screw_alone():
    b0 = mounting_screw_body()
    return s3d.assembly("mounting_screw_alone", b0)


def mounting_screw_body():
    return s3d.group(
        "mounting_screw_body",
        s3d.transform(mounting_screw("mounting_screw"), x=0, y=0, z=7.25, rx=0, ry=0, rz=0),
    )


def mounting_screw(name, shaft_d=4, shaft_l=10, head_d=7, head_l=4):
    shaft = s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.transform(shaft, z=-2.25)
    head = s3d.extrude(name + "_head", s3d.circle(head_d), head_l, both=True)
    head = s3d.transform(head, z=4.75)
    tab = s3d.extrude(name + "_tab", s3d.rect(head_d * 0.28, head_d * 0.10), 0.5, both=True)
    tab = s3d.transform(tab, x=head_d * 0.30, y=head_d * 0.20, z=7)
    s3d.join(shaft, head, tab)
    s3d.hole(shaft, 1, on=s3d.bbox(shaft, "+Z").move(x=-head_d * 0.25), depth=0.5)
    return shaft
