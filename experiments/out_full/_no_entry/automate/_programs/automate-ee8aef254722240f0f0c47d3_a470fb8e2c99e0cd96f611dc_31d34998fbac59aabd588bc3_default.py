import sand3d as s3d
import math


def shelving_rack():
    part_c = part_c_body()
    sliding_shelf_rail = shelf_rail(part_c, "sliding_shelf_rail", x=-65, y=-30, z=120.29)
    opposite_shelf_rail = shelf_rail(part_c, "opposite_shelf_rail", x=-65, y=30, z=11.84, rx=180, range=(-196.2, 11.8))
    return s3d.assembly("shelving_rack", part_c, sliding_shelf_rail, opposite_shelf_rail)


def shelf_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-118.3, 89.7)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    side_rail = s3d.at(shelf_rail_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", side_rail, frame, kind="prismatic", range=range)
    return side_rail


def part_c_body():
    crossbar_1 = s3d.transform(block("crossbar_1", sx=2, sy=2, sz=130), y=-31, z=119.29, ry=90)
    side_rail_1 = s3d.transform(block("side_rail_1", sx=2, sy=2, sz=60), x=-66, z=209, rx=90)
    crossbar_2 = s3d.transform(block("crossbar_2", sx=2, sy=2, sz=130), y=-31, z=12.84, ry=90)
    upright_1 = s3d.transform(block("upright_1", sx=2, sy=2, sz=210), x=-66, y=31, z=105)
    upright_2 = s3d.transform(block("upright_2", sx=2, sy=2, sz=210), x=66, y=-31, z=105)
    upright_3 = s3d.transform(block("upright_3", sx=2, sy=2, sz=210), x=-66, y=-31, z=105)
    side_rail_4 = s3d.transform(block("side_rail_4", sx=2, sy=2, sz=60), x=66, z=209, rx=90)
    side_rail_5 = s3d.transform(block("side_rail_5", sx=2, sy=2, sz=60), x=66, z=12.84, rx=90)
    crossbar_3 = s3d.transform(block("crossbar_3", sx=2, sy=2, sz=130), y=31, z=209, ry=90)
    crossbar_4 = s3d.transform(block("crossbar_4", sx=2, sy=2, sz=130), y=31, z=12.84, ry=90)
    upright_4 = s3d.transform(block("upright_4", sx=2, sy=2, sz=210), x=66, y=31, z=105)
    crossbar_5 = s3d.transform(block("crossbar_5", sx=2, sy=2, sz=130), y=-31, z=209, ry=90)
    side_rail_6 = s3d.transform(block("side_rail_6", sx=2, sy=2, sz=60), x=66, z=119.29, rx=90)
    crossbar_6 = s3d.transform(block("crossbar_6", sx=2, sy=2, sz=130), y=31, z=119.29, ry=90)
    return s3d.group(
        "part_c_body",
        crossbar_1,
        side_rail_1,
        crossbar_2,
        upright_1,
        upright_2,
        upright_3,
        side_rail_4,
        side_rail_5,
        crossbar_3,
        crossbar_4,
        upright_4,
        crossbar_5,
        side_rail_6,
        crossbar_6,
    )


def shelf_rail_body(name):
    piece = s3d.transform(block(f"{name}_piece", sx=2, sy=2, sz=60), x=-1, y=30, z=-1, rx=90)
    return s3d.group(name, piece)


def block(name, sx=2, sy=2, sz=130):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
