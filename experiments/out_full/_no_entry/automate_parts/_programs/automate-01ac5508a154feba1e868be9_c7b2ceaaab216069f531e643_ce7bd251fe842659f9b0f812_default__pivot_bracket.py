import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=8.31, rx=0, ry=0, rz=0),
    )


def pivot_bracket(name, w=13.1, t=5, h=16.63, shaft_d=13.1, bore_d=3.1, center_z=1.77):
    # The upper semicircular crown is centered at center_z; its radius is half the width.
    r = shaft_d / 2
    lower_z = center_z - (h - r)
    outline = s3d.poly(
        [
            (-w / 2, lower_z),
            (w / 2, lower_z),
            (w / 2, center_z),
            s3d.arc(center=(0, center_z), r=r, start=0, end=180),
            (-w / 2, lower_z),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True, on=s3d.Frame(normal=(0, -1, 0)))
    s3d.hole(plate, bore_d, on=s3d.Frame(origin=(0, 0, center_z), normal=(0, -1, 0)))
    return plate
