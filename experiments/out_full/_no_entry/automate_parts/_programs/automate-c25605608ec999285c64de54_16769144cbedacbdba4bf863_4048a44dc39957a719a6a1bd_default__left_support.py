import math

import sand3d as s3d


def left_support_alone():
    b0 = left_support_body()
    return s3d.assembly("left_support_alone", b0)


def left_support_body():
    return s3d.group(
        "left_support_body",
        s3d.transform(left_support("left_support"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def left_support(name, width=19.05, depth=76.2, height=101.6):
    upper_h = height / 4
    lower_h = height * 9 / 16
    web_h = height * 3 / 16
    upper = s3d.at(
        s3d.extrude(name + " upper", s3d.rect(width, depth), upper_h, both=True), z=height * 3 / 8
    )
    lower = s3d.at(
        s3d.extrude(name + " lower", s3d.rect(width, depth), lower_h, both=True), z=-height * 7 / 32
    )
    web = s3d.at(
        s3d.extrude(name + " web", s3d.rect(width / 2, depth), web_h, both=True),
        x=-width / 4,
        z=height * 5 / 32,
    )
    return s3d.join(upper, lower, web)
