import math

import sand3d as s3d


def pivot_bushing_alone():
    b0 = pivot_bushing_body()
    return s3d.assembly("pivot_bushing_alone", b0)


def pivot_bushing_body():
    return s3d.group(
        "pivot_bushing_body",
        s3d.transform(pivot_bushing("pivot_bushing"), x=0, y=0, z=4.45, rx=0, ry=0, rz=0),
    )


def pivot_bushing(
    name, width=8.89, length=13.21, shaft_d=6.35, shaft_length=10.16, face_d=8.38, letter_size=4.8
):
    bevel = (width - face_d) / 2
    r = width / 2
    neck = shaft_d / 2
    end = length / 2
    cone_end = shaft_length / 2 + r - neck
    profile = s3d.poly(
        [
            (0, -end),
            (face_d / 2, -end),
            (r, -cone_end),
            (neck, -shaft_length / 2),
            (neck, shaft_length / 2),
            (r, cone_end),
            (face_d / 2, end),
            (0, end),
        ]
    )
    body = s3d.revolve(name, profile)
    end_mark(body, shaft_d, bevel, end, letter_size)
    return s3d.transform(body, rx=90)


def end_mark(body, diameter, depth, end, size):
    s3d.hole(body, diameter, depth=depth, on=body.face("top"))
    s3d.hole(body, diameter, depth=depth, on=body.face("bottom"))
    lettering = s3d.at(s3d.extrude("identification", s3d.text("RC", size), depth), z=end - depth)
    back = s3d.transform(s3d.copy(lettering), ry=180)
    s3d.join(body, lettering, back)
