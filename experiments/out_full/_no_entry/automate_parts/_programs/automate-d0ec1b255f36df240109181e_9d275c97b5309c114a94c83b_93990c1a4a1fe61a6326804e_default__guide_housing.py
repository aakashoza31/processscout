import math

import sand3d as s3d


def guide_housing_alone():
    b0 = guide_housing_body()
    return s3d.assembly("guide_housing_alone", b0)


def guide_housing_body():
    return s3d.group(
        "guide_housing_body",
        s3d.transform(guide_housing("guide_housing"), x=0, y=0, z=8.53, rx=0, ry=0, rz=0),
    )


def guide_housing(
    name,
    length=54.91,
    width=8.27,
    height=17.05,
    corner_d=6.13,
    tongue_length=3.36,
    tongue_width=3.02,
    tongue_height=4.48,
    tongue_y=0.25,
    tongue_z=2.67,
    opening_width=1.84,
    opening_height=3.10,
    opening_y=0.29,
    opening_z=2.84,
):
    body = s3d.extrude(
        name, s3d.rect(height, width, r=corner_d / 2), length - tongue_length, both=True
    )
    body = s3d.at(body, ry=90, x=tongue_length / 2)
    tongue = end_tongue(
        tongue_length,
        tongue_width,
        tongue_height,
        opening_width,
        opening_height,
        opening_y - tongue_y,
        opening_z - tongue_z,
    )
    tongue = s3d.at(tongue, ry=90, x=-length / 2, y=tongue_y, z=tongue_z)
    return s3d.join(body, tongue)


def end_tongue(length, width, height, opening_width, opening_height, offset_y, offset_z):
    tongue = s3d.extrude("tongue", s3d.rect(height, width), length)
    s3d.pocket(
        tongue,
        s3d.rect(opening_height, opening_width),
        on=tongue.face("top").move(x=-offset_z, y=offset_y),
    )
    return tongue
