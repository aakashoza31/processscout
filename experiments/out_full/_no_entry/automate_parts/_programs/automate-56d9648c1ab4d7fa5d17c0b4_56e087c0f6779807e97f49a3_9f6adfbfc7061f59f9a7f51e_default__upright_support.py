import math

import sand3d as s3d


def upright_support_alone():
    b0 = upright_support_body()
    return s3d.assembly("upright_support_alone", b0)


def upright_support_body():
    return s3d.group(
        "upright_support_body",
        s3d.transform(upright_support("upright_support"), x=0, y=0, z=171.45, rx=0, ry=0, rz=0),
    )


def upright_support(name, width=133.35, depth=88.9, height=342.9):
    thickness = 19.05
    foot_height = 19.05
    upright = s3d.at(
        s3d.extrude("upright", s3d.rect(thickness, depth), height, both=True),
        x=width / 2 - thickness / 2,
    )
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(width, depth), foot_height, both=True),
        z=-height / 2 + foot_height / 2,
    )
    support = s3d.join(upright, foot)
    bore = s3d.at(
        s3d.cylinder("bore", 6.35, thickness),
        x=width / 2 - thickness / 2,
        z=height / 2 - 11.61,
        ry=90,
    )
    s3d.cut(support, bore)
    return support
