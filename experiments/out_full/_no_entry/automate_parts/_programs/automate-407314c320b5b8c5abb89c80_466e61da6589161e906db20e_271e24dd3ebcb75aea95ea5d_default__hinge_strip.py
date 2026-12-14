import math

import sand3d as s3d


def hinge_strip_alone():
    b0 = hinge_strip_body()
    return s3d.assembly("hinge_strip_alone", b0)


def hinge_strip_body():
    return s3d.group(
        "hinge_strip_body",
        s3d.transform(hinge_strip("hinge_strip"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def hinge_strip(
    name,
    w=10,
    d=4.5,
    h=60,
    web=1,
    lip=1.5,
    end_length=10,
    hole_d=2,
    bore_d=4.5,
    hole_x=0.97,
    hole_z=26.58,
):
    outline = s3d.poly(
        [
            (-w / 2, -d / 2 + lip),
            (-w / 2 + lip, -d / 2),
            (-w / 2 + 2 * lip, -d / 2 + lip),
            (w / 2 - lip, -d / 2 + lip),
            (w / 2, d / 2 - lip),
            (w / 2 - lip, d / 2),
            (-w / 4, d / 2),
            s3d.spline(
                [(-w / 4, d / 2), (-w / 2 + lip / 2, d / 2 - web / 4), (-w / 2, d / 2 - web * 0.8)],
                tangents=((-1, 0), (-1, -0.5)),
            ),
        ]
    )
    rail = s3d.extrude(name, outline, h, both=True)
    rail = relieve_middle(rail, w, d, h - 2 * end_length, web, lip)
    return end_bores(rail, hole_d, bore_d, hole_x, hole_z, d, lip)


def relieve_middle(rail, w, d, length, web, lip):
    profile = s3d.poly(
        [
            (-w / 2 + 2 * lip, -d / 2 + lip),
            (-w / 4 + lip - web * 0.1, d / 2 - web),
            (w / 4, d / 2 - web),
            (w / 4, -d / 2),
        ]
    )
    tool = s3d.extrude("middle_relief", profile, length, both=True)
    return s3d.cut(rail, tool)


def end_bores(rail, diameter, counter_d, x, z, depth, lip):
    frame = s3d.Frame((x, depth / 2, 0), normal=(0, 1, 0), up=(1, 0, 0))
    return s3d.hole(rail, diameter, cbore=(counter_d, lip), on=s3d.grid(2, 1, 2 * z, on=frame))
