import math
import sand3d as s3d


def drill_press():
    press_head_carriage = press_head_carriage_body()
    spindle_carriage = spindle_sleeve_support(press_head_carriage, "spindle_carriage", x=-0.02, y=0.85, z=34.97, rx=90)
    guide_post_carriage = post_support(press_head_carriage, "guide_post_carriage", x=-10.02, y=-98.66, z=48.12)
    part_h_body = bracket(press_head_carriage, "part_h_body", x=24.98, y=-98.69, z=-0.03)
    spindle_rod_carriage = spindle(spindle_carriage, "spindle_rod_carriage", z=-20, rx=180)
    handle_carriage = handle_pivot(part_h_body, "handle_carriage", x=-25, y=-12, z=35, rx=-90)
    grip_carriage = grip(handle_carriage, "grip_carriage", rx=180)
    return s3d.assembly(
        "drill_press",
        press_head_carriage,
        spindle_carriage,
        guide_post_carriage,
        part_h_body,
        spindle_rod_carriage,
        handle_carriage,
        grip_carriage,
    )


def spindle_sleeve_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_carriage = s3d.at(spindle_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", spindle_carriage, frame, kind="prismatic", range=(0, 99.5))


def post_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_post_carriage = s3d.at(guide_post_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", guide_post_carriage, frame, kind="prismatic", range=(-48.2, 0))


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_h_body = s3d.at(part_h_body_body(name), on=frame)
    return s3d.joint(f"{name}_slide", part_h_body, frame, kind="prismatic", range=(-9, 9))


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_rod_carriage = s3d.at(spindle_rod_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", spindle_rod_carriage, frame, kind="prismatic", range=(-19.8, 0))


def handle_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle_carriage = s3d.at(handle_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", handle_carriage, frame, kind="prismatic", range=(0, 12))


def grip(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    grip_carriage = s3d.at(grip_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", grip_carriage, frame, kind="prismatic", range=(0, 10))


def press_head_carriage_body():
    upper_bearing_block_piece = s3d.transform(
        upper_bearing_block("press_head_carriage_upper_bearing_block"), x=-0.02, y=-83.66, z=27.36, rz=180
    )
    press_head_piece = s3d.transform(press_head("press_head_carriage_press_head"), x=-0.02, y=-73.69, z=44.97)
    return s3d.group("press_head_carriage", upper_bearing_block_piece, press_head_piece)


def spindle_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", 15, 120, 10.35), z=-60, rx=90)
    return s3d.group(name, piece)


def guide_post_carriage_body(name):
    guide_post_piece = s3d.transform(guide_post(f"{name}_guide_post"), x=10, y=15, z=70)
    lower_block_piece = s3d.transform(lower_bearing_block(f"{name}_lower_bearing_block"), x=10, y=15, z=10, rz=180)
    return s3d.group(name, guide_post_piece, lower_block_piece)


def part_h_body_body(name):
    piece = s3d.transform(part_h(f"{name}_piece"), x=-20.5, y=-5, z=45)
    return s3d.group(name, piece)


def spindle_rod_carriage_body(name):
    piece = s3d.transform(spindle_shaft(f"{name}_piece"), z=74.8, rx=90)
    return s3d.group(name, piece)


def handle_carriage_body(name):
    piece = s3d.transform(handle_pin(f"{name}_piece"), z=-30, rx=90)
    return s3d.group(name, piece)


def grip_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", 10, 50, 5.1), z=25, rx=90)
    return s3d.group(name, piece)


def handle_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 60.0, both=True), rx=90)


def upper_bearing_block(name, w=20, length=30, h=14.78):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    large = s3d.at(s3d.extrude("large_bore", s3d.circle(10.2), 27.5, both=True), y=-1.25, z=7.61, rx=90)
    small = s3d.at(s3d.extrude("small_bore", s3d.circle(8.2), 2, both=True), y=14, z=7.61, rx=90)
    bevel = s3d.at(s3d.cone("lead_in", 9.2, 0.5, d2=8.2), y=12.75, z=7.61, rx=90)
    s3d.cut(body, large, small, bevel)
    return body


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def spindle_shaft(name, length=149.8, diameter=9.5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, y=-0.1)
    return s3d.fillet(shaft, 0.2, edges="top bottom")


def guide_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(15.0), 100.0, both=True))


def press_head(
    name,
    w=50,
    d=50,
    h=90,
    bore_d=51.51,
    throat_w=20.1,
    throat_h=50,
    throat_depth=30.05,
    slot_d=10.2,
    slot_pitch=14,
    slot_z=-3,
    flare=4.09,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cross_bore(body, bore_d, w / 2, -12.89, 6.35, w)
    s3d.hole(body, 16, depth=20, on=s3d.Frame((0, -10, h / 2)))
    throat(body, throat_w, throat_h, throat_depth, d)
    front_slot(body, slot_d, slot_pitch, slot_z, d - throat_depth, d, flare)
    return body


def cross_bore(body, diameter, depth, y, z, width):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((-width / 2, y, z), normal=(-1, 0, 0)))


def throat(body, width, height, depth, overall_depth):
    return s3d.pocket(
        body, s3d.rect(width, height), depth=depth, on=s3d.Frame((0, -overall_depth / 2, 0), normal=(0, -1, 0))
    )


def front_slot(body, diameter, pitch, z, length, depth, flare):
    frame = s3d.Frame((0, depth / 2 - length, z), normal=(0, 1, 0), up=(0, 0, 1)).turn(rz=90)
    tool = s3d.extrude("flared_slot", s3d.slot(pitch + diameter, diameter), length, taper=-flare, on=frame)
    return s3d.cut(body, tool)


def part_h(name, w=41, d=10, h=90):
    blank = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    lower = s3d.extrude("lower_tool", s3d.circle(62.86), d, both=True)
    lower = s3d.at(lower, x=-35.1, z=-17.17, rx=90)
    middle = s3d.extrude("middle_tool", s3d.circle(8.2), d, both=True)
    middle = s3d.at(middle, x=-4.5, z=-10, rx=90)
    upper = s3d.extrude("upper_tool", s3d.circle(90.11), d, both=True)
    upper = s3d.at(upper, x=-42.42, z=20.66, rx=90)
    return s3d.cut(blank, lower, middle, upper)


def lower_bearing_block(
    name,
    w=20,
    d=30,
    h=20,
    small_d=8.2,
    large_d=10.2,
    roof_run=5,
    roof_angle=35,
    relief_w=14,
    relief_depth=0.3,
    lip=2.5,
    bevel=0.5,
):
    drop = roof_run * math.tan(math.radians(roof_angle))
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - drop),
            (w / 2 - roof_run, h / 2),
            (-w / 2 + roof_run, h / 2),
            (-w / 2, h / 2 - drop),
        ]
    )
    block = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    bottom_relief(block, relief_w, d, relief_depth, h)
    bearing_bores(block, d, h, small_d, large_d, lip, bevel)
    return block


def bottom_relief(block, width, depth, amount, height):
    s3d.pocket(block, s3d.rect(width, depth), depth=amount, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1)))


def bearing_bores(block, depth, height, small_d, large_d, lip, bevel):
    s3d.hole(block, small_d, depth=depth, on=s3d.Frame((0, -depth / 2, -height / 2), normal=(0, -1, 0)))
    s3d.hole(block, large_d, depth=depth - lip, on=s3d.Frame((0, -depth / 2, -height / 2), normal=(0, -1, 0)))
    s3d.hole(
        block,
        small_d,
        depth=lip,
        on=s3d.Frame((0, depth / 2 - lip, -height / 2), normal=(0, -1, 0)),
        csk=(small_d + 2 * bevel, 90),
    )
