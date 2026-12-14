import math
import sand3d as s3d


def linear_slide():
    part_d = part_d_body()
    left_slide_block = slider(part_d, "left_slide_block", x=-24.64, y=15.5, z=19.82, rx=-90)
    upper_slide_block = slider(part_d, "upper_slide_block", x=0.24, y=15.5, z=4.04, rx=-90)
    lower_slide_block = slider(part_d, "lower_slide_block", x=-43.76, y=15.5, z=36.04, rx=-90)
    moving_carriage = carriage(part_d, "moving_carriage", x=-55.76, y=15.5, z=20.04, rx=90)
    return s3d.assembly("linear_slide", part_d, left_slide_block, upper_slide_block, lower_slide_block, moving_carriage)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide_block = s3d.at(slide_block_body(name), on=frame)
    s3d.joint(f"{name}_slide", slide_block, frame, kind="prismatic", range=(-6, 5))
    return slide_block


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(moving_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(-5, 1))
    return carriage_body


def part_d_body():
    inner = s3d.transform(inner_guide_rail("part_d_body_inner_guide_rail"), x=0.01, y=-15.4, z=20.04)
    outer = s3d.transform(outer_guide_rail("part_d_body_outer_guide_rail"), x=-0.01, y=0, z=20.04)
    return s3d.group("part_d_body", inner, outer)


def slide_block_body(name):
    piece = s3d.transform(block(f"{name}_piece", 30, 9, 4), z=-15, ry=90, rz=90)
    return s3d.group(name, piece)


def moving_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 35, 9, 30), z=17.5, ry=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def inner_guide_rail(name, length=200, depth=10.2, height=40):
    rail = s3d.extrude(name, s3d.rect(length, height), depth, both=True)
    s3d.hole(rail, 2.5, depth=depth, on=s3d.grid(2, 1, 180).move(y=16))
    s3d.hole(rail, 2.5, depth=depth, on=s3d.grid(2, 1, 180).move(y=-16))
    s3d.hole(rail, 4, depth=depth, on=s3d.grid(2, 1, 180))
    tall = s3d.at(s3d.extrude("tall_opening", s3d.rect(9, 29), depth + 1, both=True), x=-55)
    upper = s3d.at(s3d.extrude("upper_opening", s3d.rect(10, 4), depth + 1, both=True), x=-25, y=16)
    lower = s3d.at(s3d.extrude("lower_opening", s3d.rect(10, 4), depth + 1, both=True), x=20, y=-16)
    s3d.cut(rail, tall, upper, lower)
    return s3d.at(rail, rx=90)


def outer_guide_rail(
    name,
    length=200,
    depth=41,
    height=40,
    wall=10,
    recess=5,
    slot_width=9.5,
    small_bore=2.5,
    bore=4,
    pin_d=3,
    track_start=20.5,
    pocket_start=-60.5,
    upper_start=-49,
    lower_start=-4.5,
):
    face_y = depth / 2 - wall
    rail = s3d.at(s3d.extrude(name, s3d.rect(length, wall), height, both=True), y=(depth - wall) / 2)
    rail = guide_tracks(rail, length, face_y, track_start)
    rail = face_recess(rail, pocket_start, slot_width, height - 2 * recess, 0, face_y, recess)
    rail = face_recess(rail, upper_start, slot_width, recess, height / 2 - recess / 2, face_y, recess)
    rail = face_recess(rail, lower_start, slot_width, recess, -height / 2 + recess / 2, face_y, recess)
    rail = mounting_bores(rail, length, depth, height, wall, bore, small_bore)
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), depth - wall, both=True),
        rx=90,
        x=-length / 2 + wall,
        y=-recess,
        z=-height / 4,
    )
    return s3d.join(rail, pin)


def face_recess(rail, x, width, height, z, y, depth):
    return s3d.pocket(rail, s3d.rect(width, height), depth=depth, on=s3d.Frame((x + width / 2, y, z), (0, -1, 0)))


def mounting_bores(rail, length, depth, height, wall, bore, small_bore):
    front = s3d.Frame((0, depth / 2, 0), (0, 1, 0))
    rail = s3d.hole(rail, bore, on=s3d.grid(2, 1, length - 2 * wall, on=front))
    return s3d.hole(rail, small_bore, on=s3d.grid(2, 2, length - 2 * wall, height - 2 * bore, on=front))


def guide_tracks(rail, length, y, start, reach=6, low=3.5, high=10.8):
    profile = s3d.poly(
        [(y - 1, low - 1), (y + reach, low + reach / 2), (y + reach * 2 / 3, high), (y - 1, high - reach / 3)]
    )
    tool = s3d.extrude("angled_track", profile, length / 2 - start)
    tool = s3d.at(tool, rx=90, rz=90, x=start)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(rail, tool, twin)
