import math

import sand3d as s3d


def vertical_drive_housing_alone():
    b0 = vertical_drive_housing_body()
    return s3d.assembly("vertical_drive_housing_alone", b0)


def vertical_drive_housing_body():
    return s3d.group(
        "vertical_drive_housing_body",
        s3d.transform(
            vertical_drive_housing("vertical_drive_housing"), x=0, y=0, z=35.09, rx=0, ry=0, rz=0
        ),
    )


def vertical_drive_housing(
    name, w=55.02, d=102.52, h=70.19, wall=2.5, radius=5, flange_x=4.25, flange_length=20
):
    body_depth = d - flange_length
    body_y = flange_length / 2
    outer = s3d.at(s3d.extrude(name, s3d.rect(w, body_depth, r=radius), h, both=True), y=body_y)
    outer = hollow(outer, w, body_depth, h, wall, radius, body_y)
    root_y = -d / 2 + flange_length
    profile = s3d.poly(
        [
            (flange_x, -d / 2),
            (flange_x + 2 * wall, -d / 2),
            (flange_x + 2 * wall, root_y - radius),
            s3d.arc(
                center=(flange_x + 2 * wall + radius, root_y - radius), r=radius, start=180, end=90
            ),
            (flange_x, root_y),
        ]
    )
    flange = s3d.extrude("flange", profile, h, both=True)
    return s3d.join(outer, flange)


def hollow(ob, w, d, h, wall, radius, y):
    tool = s3d.at(
        s3d.extrude(
            "cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=radius - wall), h - wall, both=True
        ),
        y=y,
        z=-wall / 2,
    )
    return s3d.cut(ob, tool)
