import math

import sand3d as s3d


def twin_post_holder_alone():
    b0 = twin_post_holder_body()
    return s3d.assembly("twin_post_holder_alone", b0)


def twin_post_holder_body():
    return s3d.group(
        "twin_post_holder_body",
        s3d.transform(twin_post_holder("twin_post_holder"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def twin_post_holder(name, diameter=65, spacing=28.21, height=30, bore=61, floor=2):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), height, both=True), x=-spacing)
    other = s3d.at(s3d.extrude("other_lobe", s3d.circle(diameter), height, both=True), x=spacing)
    s3d.join(body, other)
    s3d.hole(
        body,
        bore,
        depth=height - floor,
        on=[s3d.Frame((-spacing, 0, height / 2)), s3d.Frame((spacing, 0, height / 2))],
    )
    return body
