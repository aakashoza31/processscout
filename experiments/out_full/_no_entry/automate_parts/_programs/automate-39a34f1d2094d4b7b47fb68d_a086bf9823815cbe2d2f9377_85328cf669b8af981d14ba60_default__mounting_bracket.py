import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=92,
    d=20,
    h=30,
    hole_d=9,
    counter_d=14.25,
    counter_depth=8,
    end_margin=10,
    cross_d=18,
    cross_z=5.5,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    mounting_holes(body, hole_d, counter_d, counter_depth, w - 2 * end_margin)
    transverse_bore(body, cross_d, cross_z)
    return body


def mounting_holes(body, diameter, counter_diameter, counter_depth, pitch):
    return s3d.hole(
        body,
        diameter,
        cbore=(counter_diameter, counter_depth),
        on=s3d.grid(2, 1, pitch, on=body.face("top")),
    )


def transverse_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.bbox(body, "-Y").move(y=height))
