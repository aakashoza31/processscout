import math

import sand3d as s3d


def machine_screw_alone():
    b0 = machine_screw_body()
    return s3d.assembly("machine_screw_alone", b0)


def machine_screw_body():
    return s3d.group(
        "machine_screw_body",
        s3d.transform(machine_screw("machine_screw"), x=0, y=0, z=40.45, rx=0, ry=0, rz=0),
    )


def machine_screw(name, shaft_d=6.35, shaft_l=75.25, head_d=14.22):
    shaft = s3d.thread("shaft", shaft_d, shaft_l, 1.25)
    shaft = s3d.transform(shaft, z=-0.96 - shaft_l / 2)
    radius = head_d / 2
    head = s3d.revolve(
        "head",
        [
            (0, 0),
            (radius, 0),
            (radius, 0.84),
            (radius * 0.96, 2.6),
            (radius * 0.72, 4.3),
            (radius * 0.36, 5.4),
            (0, 6.245),
        ],
    )
    head = s3d.transform(head, z=36.66)
    screw = s3d.join(shaft, head)
    screw = s3d.hole(screw, 4.2, depth=3.4, on=s3d.local(screw, 0, 0, 42.1))
    return screw
