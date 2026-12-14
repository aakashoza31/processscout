import math

import sand3d as s3d


def handle_housing_alone():
    b0 = handle_housing_body()
    return s3d.assembly("handle_housing_alone", b0)


def handle_housing_body():
    return s3d.group(
        "handle_housing_body",
        s3d.transform(handle_housing("handle_housing"), x=0, y=0, z=18.75, rx=0, ry=0, rz=0),
    )


def handle_housing(
    name, w=37.5, depth=45.67, h=37.5, wall=6.25, back=10, stem_d=15, stem_l=15, bore_d=10, radius=5
):
    cup_l = depth - stem_l
    rear = -depth / 2 + stem_l
    body = s3d.extrude(name, s3d.rect(w, h), cup_l)
    s3d.fillet(body, radius, edges="bottom")
    body = s3d.at(body, rx=-90, y=rear)
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), rx=90, y=rear)
    body = s3d.join(body, stem)
    body = square_cavity(body, w - 2 * wall, h - 2 * wall, cup_l - back)
    body = s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return body


def square_cavity(ob, w, h, depth):
    return s3d.pocket(ob, s3d.rect(w, h), depth=depth, on=s3d.bbox(ob, "+Y"))
