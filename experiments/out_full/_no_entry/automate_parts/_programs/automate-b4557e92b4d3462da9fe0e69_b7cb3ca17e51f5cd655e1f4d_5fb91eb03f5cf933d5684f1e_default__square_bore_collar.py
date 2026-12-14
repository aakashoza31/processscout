import math

import sand3d as s3d


def square_bore_collar_alone():
    b0 = square_bore_collar_body()
    return s3d.assembly("square_bore_collar_alone", b0)


def square_bore_collar_body():
    return s3d.group(
        "square_bore_collar_body",
        s3d.transform(square_bore_collar("square_bore_collar"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def square_bore_collar(
    name,
    d=50,
    h=20,
    bore_w=32,
    bore_d=24,
    corner_r=5,
    bolt_d=5,
    bolt_pitch=35,
    counterbore_d=10,
    counterbore_depth=5,
    cross_d=5.5,
):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    body = square_opening(body, bore_w, bore_d, corner_r, h)
    body = fixing_holes(body, bolt_d, bolt_pitch, counterbore_d, counterbore_depth)
    body = transverse_hole(body, cross_d)
    return body


def square_opening(body, w, d, r, h):
    return s3d.cut(body, s3d.extrude("opening", s3d.rect(w, d, r=r), h, both=True))


def fixing_holes(body, d, pitch, cb_d, cb_depth):
    return s3d.hole(
        body, d, on=s3d.grid(1, 2, 0, pitch, on=body.face("top")), cbore=(cb_d, cb_depth)
    )


def transverse_hole(body, d):
    return s3d.hole(body, d, on=s3d.bbox(body, "+X"))
