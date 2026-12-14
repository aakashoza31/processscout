import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def guide_plate(name, width=80, depth=80, thickness=2, post_height=28, post_width=12):
    plate = s3d.extrude(name, s3d.rect(width, depth, r=5), thickness, both=True)
    plate = s3d.at(plate, z=-14)
    s3d.hole(plate, 10, on=s3d.ring(4, 30.52, start=45, angle=360))
    slot_tool = s3d.extrude("long_slots", s3d.slot(46, 10), thickness + 2, both=True)
    slot_tool = s3d.at(slot_tool, x=25, z=-14, rz=90)
    s3d.cut(plate, slot_tool, s3d.transform(s3d.copy(slot_tool), mirror="x"))
    opening = s3d.extrude("opening", s3d.rect(34, 18), thickness + 2, both=True)
    s3d.cut(plate, s3d.at(opening, z=-14))
    narrow = s3d.extrude("end_slots", s3d.rect(34, 4), thickness + 2, both=True)
    s3d.cut(plate, s3d.at(s3d.copy(narrow), y=30, z=-14), s3d.at(narrow, y=-30, z=-14))
    post = s3d.extrude("post", s3d.rect(post_width, post_width), post_height)
    s3d.hole(post, 3.3, depth=post_height, on=(0, 0))
    post = s3d.at(post, z=-13, y=16.75)
    s3d.join(plate, post, s3d.transform(s3d.copy(post), mirror="y"))
    return plate
