import math

import sand3d as s3d


def adjustment_screw_alone():
    b0 = adjustment_screw_body()
    return s3d.assembly("adjustment_screw_alone", b0)


def adjustment_screw_body():
    return s3d.group(
        "adjustment_screw_body",
        s3d.transform(adjustment_screw("adjustment_screw"), x=0, y=0, z=20.27, rx=0, ry=0, rz=0),
    )


def adjustment_screw(
    name,
    shaft_d=6.35,
    shaft_l=34.93,
    head_d=11.95,
    pitch=1.27,
    head_bottom=15.57,
    head_top=18.92,
    sphere_z=13.86,
    socket_flat=3.97,
    socket_depth=2.35,
):
    shaft = s3d.at(s3d.thread(name, shaft_d, shaft_l, pitch), z=head_bottom - shaft_l)
    crown = screw_head(head_d, sphere_z, head_bottom, head_top)
    screw = s3d.join(shaft, crown)
    s3d.pocket(
        screw,
        s3d.polygon(6, socket_flat / (3**0.5 / 2)),
        depth=socket_depth,
        on=s3d.Frame((0, 0, head_top)),
    )
    return screw


def screw_head(diameter, centre_z, bottom, top):
    crown = s3d.at(s3d.sphere("crown", diameter), z=centre_z - diameter / 2)
    clip = s3d.at(s3d.extrude("clip", s3d.rect(diameter * 2, diameter * 2), top - bottom), z=bottom)
    return s3d.intersect(crown, clip)
