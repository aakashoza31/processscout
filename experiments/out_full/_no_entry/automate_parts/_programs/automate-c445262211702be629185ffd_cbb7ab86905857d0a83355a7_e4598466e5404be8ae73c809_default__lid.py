import math

import sand3d as s3d


def lid_alone():
    b0 = lid_body()
    return s3d.assembly("lid_alone", b0)


def lid_body():
    return s3d.group(
        "lid_body",
        s3d.transform(lid("lid"), x=0, y=0, z=13.95, rx=0, ry=0, rz=0),
    )


def lid(
    name,
    width=50.5,
    depth=5,
    height=27.9,
    radius=2.175,
    rebate_y=0.07,
    lip_y=1.25,
    root_z=11.45,
    upper_lip=12.2,
    lower_lip=12.31,
):
    outline = lid_section(depth, height, radius, rebate_y, lip_y, root_z, upper_lip, lower_lip)
    part = s3d.extrude(name, outline, width, both=True)
    return s3d.at(part, rx=90, rz=90)


def lid_section(depth, height, radius, rebate_y, lip_y, root_z, upper_lip, lower_lip):
    back = -depth / 2
    crown = height / 2
    cy = back + radius
    cz = crown - radius
    return s3d.poly(
        [
            (back, -cz),
            (back, cz),
            s3d.arc(center=(cy, cz), r=radius, start=180, end=90),
            (rebate_y, crown),
            (rebate_y, root_z),
            (lip_y, root_z),
            (lip_y, upper_lip),
            (depth / 2, upper_lip),
            (depth / 2, -lower_lip),
            (lip_y, -lower_lip),
            (lip_y, -root_z),
            (rebate_y, -root_z),
            (rebate_y, -crown),
            (cy, -crown),
            s3d.arc(center=(cy, -cz), r=radius, start=270, end=180),
        ]
    )
