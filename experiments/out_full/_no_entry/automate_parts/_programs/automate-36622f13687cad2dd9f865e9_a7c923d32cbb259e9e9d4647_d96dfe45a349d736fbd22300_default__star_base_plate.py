import math

import sand3d as s3d


def star_base_plate_alone():
    b0 = star_base_plate_body()
    return s3d.assembly("star_base_plate_alone", b0)


def star_base_plate_body():
    return s3d.group(
        "star_base_plate_body",
        s3d.transform(star_base_plate("star_base_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def star_base_plate(name, width=355.6, depth=355.6, thickness=25.4):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    return underside_relief(plate, width, depth, thickness)


def underside_relief(plate, width, depth, thickness):
    relief_width = width * 0.60
    relief_depth = depth * 0.60
    cutter_height = thickness * 0.32
    cutter = s3d.extrude(
        "relief_tool", s3d.rect(relief_width, relief_depth, r=thickness * 0.6), cutter_height
    )
    cutter = s3d.at(cutter, z=-thickness / 2)
    s3d.cut(plate, cutter)
    return s3d.fillet(plate, thickness * 0.12, edges="cut")
