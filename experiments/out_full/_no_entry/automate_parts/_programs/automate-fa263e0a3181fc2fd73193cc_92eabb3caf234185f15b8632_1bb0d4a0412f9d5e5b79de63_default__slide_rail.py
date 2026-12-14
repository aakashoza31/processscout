import math

import sand3d as s3d


def slide_rail_alone():
    b0 = slide_rail_body()
    return s3d.assembly("slide_rail_alone", b0)


def slide_rail_body():
    return s3d.group(
        "slide_rail_body",
        s3d.transform(slide_rail("slide_rail"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def slide_rail(
    name,
    length=100,
    width=25,
    thickness=4,
    corner_radius=2,
    upper_left=-40.8,
    upper_right=40,
    lower_left=-36.13,
    lower_right=34.17,
    upper_back=-10.5,
    lower_back=-8.45,
    ledge_z=-0.98,
    roof_z=0.96,
):
    rail = s3d.extrude(name, s3d.rect(length, width, r=corner_radius), thickness, both=True)
    rail = open_recess(rail, upper_left, upper_right, upper_back, width / 2, ledge_z, roof_z)
    rail = open_recess(
        rail, lower_left, lower_right, lower_back, width / 2, -thickness / 2, ledge_z
    )
    return rail


def open_recess(rail, left, right, back, front, bottom, top):
    tool = s3d.extrude("open_recess", s3d.rect(right - left, front - back), top - bottom)
    tool = s3d.at(tool, x=(left + right) / 2, y=(back + front) / 2, z=bottom)
    return s3d.cut(rail, tool)
