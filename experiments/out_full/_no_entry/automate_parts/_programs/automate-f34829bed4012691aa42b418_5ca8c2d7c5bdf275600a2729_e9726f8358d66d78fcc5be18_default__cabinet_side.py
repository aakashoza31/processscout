import math

import sand3d as s3d


def cabinet_side_alone():
    b0 = cabinet_side_body()
    return s3d.assembly("cabinet_side_alone", b0)


def cabinet_side_body():
    return s3d.group(
        "cabinet_side_body",
        s3d.transform(cabinet_side("cabinet_side"), x=0, y=0, z=517.5, rx=0, ry=0, rz=0),
    )


def cabinet_side(name, thickness=18, width=300, height=1035):
    half_width = width / 2
    half_height = height / 2
    roof_rise = half_width
    shoulder = half_height - roof_rise
    profile = s3d.poly(
        [
            (-half_width, -half_height),
            (half_width, -half_height),
            (half_width, shoulder),
            (0, half_height),
            (-half_width, shoulder),
        ]
    )
    panel = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(panel, rx=90, rz=90)
