import math

import sand3d as s3d


def large_flanged_bushing_alone():
    b0 = large_flanged_bushing_body()
    return s3d.assembly("large_flanged_bushing_alone", b0)


def large_flanged_bushing_body():
    return s3d.group(
        "large_flanged_bushing_body",
        s3d.transform(
            large_flanged_bushing("large_flanged_bushing"), x=0, y=0, z=12, rx=0, ry=0, rz=0
        ),
    )


def large_flanged_bushing(
    name, length=25, flange_d=24, shaft_d=15, bore_d=6, flange_length=5, bevel=1
):
    left = -length / 2
    shoulder = left + flange_length
    right = length / 2
    rim = flange_d / 2
    shaft = shaft_d / 2
    outline = s3d.poly(
        [
            (0, left),
            (rim - bevel, left),
            (rim, left + bevel),
            (rim, shoulder - bevel),
            (rim - bevel, shoulder),
            (shaft, shoulder),
            (shaft, right - bevel),
            (shaft - bevel, right),
            (0, right),
        ]
    )
    body = s3d.revolve(name, outline)
    body = entry_bore(body, bore_d, bevel)
    return s3d.at(body, ry=90)


def entry_bore(body, diameter, bevel):
    return s3d.hole(body, diameter, on=body.face("bottom"), csk=(diameter + 2 * bevel, 90))
