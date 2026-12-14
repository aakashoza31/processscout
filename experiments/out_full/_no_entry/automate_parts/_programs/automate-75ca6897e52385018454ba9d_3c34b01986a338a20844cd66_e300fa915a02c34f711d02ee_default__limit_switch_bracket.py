import math

import sand3d as s3d


def limit_switch_bracket_alone():
    b0 = limit_switch_bracket_body()
    return s3d.assembly("limit_switch_bracket_alone", b0)


def limit_switch_bracket_body():
    return s3d.group(
        "limit_switch_bracket_body",
        s3d.transform(
            limit_switch_bracket("limit_switch_bracket"), x=0, y=0, z=3, rx=0, ry=0, rz=0
        ),
    )


def limit_switch_bracket(
    name, length=40, width=15, thickness=1, pad_width=14.95, pad_depth=10.02, hole_diameter=3.5
):
    flange = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    flange = s3d.at(flange, z=-2.5)
    pad = s3d.extrude("raised_switch_pad", s3d.rect(pad_width, pad_depth), 5, both=True)
    pad = s3d.at(pad, x=6.955, y=-0.15, z=0.5)
    s3d.join(flange, pad)
    s3d.hole(
        flange, hole_diameter, on=[s3d.local(flange, -3, 4.84, 0), s3d.local(flange, 17, 4.84, 0)]
    )
    return flange
