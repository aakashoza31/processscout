import math
import sand3d as s3d


def tube_roller_fixture():
    part_d = part_d_body()
    roller_carriage = carriage(part_d, "roller_carriage", x=-30.83, y=-1.66, z=120.65, rx=-90)
    return s3d.assembly("tube_roller_fixture", part_d, roller_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller_carriage = s3d.at(roller_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", roller_carriage, frame, kind="prismatic", range=(-22.2, 25.4))
    return roller_carriage


def part_d_body():
    upper_mounting_collar_piece = s3d.transform(
        upper_mounting_collar("part_d_body_upper_mounting_collar"), y=-0.05, z=120.65, rz=-90
    )
    square_guide_rod_piece = s3d.transform(square_guide_rod("part_d_body_square_guide_rod"), x=-14.29, y=-0.05, z=63.5)
    lower_mounting_collar_piece = s3d.transform(
        lower_mounting_collar("part_d_body_lower_mounting_collar"), x=12.7, y=-0.05, z=6.35, rz=-90
    )
    hollow_tube_piece = s3d.transform(hollow_tube("part_d_body_hollow_tube"), x=17.46, y=-0.05, z=63.5)
    hex_nut_piece = s3d.transform(hex_nut("part_d_body_hex_nut"), x=-30.83, y=11.06, z=120.65)
    mounting_bolt_piece = s3d.transform(mounting_bolt("part_d_body_mounting_bolt"), x=-30.83, y=-0.05, z=120.65)
    return s3d.group(
        "part_d_body",
        upper_mounting_collar_piece,
        square_guide_rod_piece,
        lower_mounting_collar_piece,
        hollow_tube_piece,
        hex_nut_piece,
        mounting_bolt_piece,
    )


def roller_carriage_body(name):
    piece = s3d.transform(sliding_roller(f"{name}_piece"), ry=90)
    return s3d.group(name, piece)


def upper_mounting_collar(name, w=57.15, d=92.08, t=12.7, bore=40.89, upper_bore=48.51, lower_bore=50.8):
    cy = (d - w) / 2
    wall = t / 4
    rail_x = t / 2 + wall / 2
    back = -d / 2
    front = cy - w / 2
    part = s3d.at(s3d.extrude(name, s3d.circle(w), t, both=True), y=cy)
    rail_length = front - back + t / 2
    rail = s3d.at(s3d.extrude("rail", s3d.rect(wall, rail_length), t, both=True), x=rail_x, y=back + rail_length / 2)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    end = s3d.at(s3d.extrude("end", s3d.rect(t + 2 * wall, wall), t, both=True), y=back + wall / 2)
    part = s3d.join(part, rail, twin, end)
    collar_bores(part, cy, t, bore, upper_bore, lower_bore)
    transverse_bores(part, t, wall, back)
    return part


def collar_bores(part, cy, t, bore, upper_bore, lower_bore):
    s3d.hole(part, bore, on=s3d.Frame((0, cy, t / 2)))
    s3d.hole(part, upper_bore, on=s3d.Frame((0, cy, t / 2)), depth=t * 3 / 8)
    s3d.hole(part, lower_bore, on=s3d.Frame((0, cy, -t / 2), normal=(0, 0, -1)), depth=t * 3 / 8)


def transverse_bores(part, t, wall, back):
    center_y = back + t + wall
    frames = s3d.grid(2, 1, wall, on=s3d.Frame((t / 2 + wall, center_y, 0), normal=(1, 0, 0)))
    s3d.hole(part, t / 2, on=frames)


def square_guide_rod(name):
    return s3d.extrude(name, s3d.rect(6.35, 6.35), 127.0, both=True)


def lower_mounting_collar(
    name, outer_d=57.15, inner_d=40.89, thick=12.7, counter_d=50.8, counter_depth=4.7625, length=66.675
):
    axis_y = length / 2 - outer_d / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thick, both=True), y=axis_y)
    body = add_fork(body, thick, length)
    body = lower_mounting_collar_collar_bores(body, inner_d, counter_d, counter_depth, thick, axis_y)
    return body


def add_fork(body, thick, length):
    outer_x = thick / 2
    inner_x = thick / 4
    tip_inner = thick * 3 / 8
    tip_y = -length / 2
    shoulder_y = tip_y + thick / 2
    root_y = -thick
    outline = s3d.poly(
        [
            (inner_x, root_y),
            (outer_x, root_y),
            (outer_x, tip_y),
            (tip_inner, tip_y),
            (tip_inner, shoulder_y),
            (inner_x, shoulder_y),
        ]
    )
    half = s3d.extrude("fork", outline, thick, both=True)
    twin = s3d.transform(s3d.copy(half), mirror="x")
    return s3d.join(body, half, twin)


def lower_mounting_collar_collar_bores(body, inner_d, counter_d, depth, thick, axis_y):
    top = s3d.Frame((0, axis_y, thick / 2))
    bottom = s3d.Frame((0, axis_y, -thick / 2), normal=(0, 0, -1))
    s3d.hole(body, inner_d, on=top)
    s3d.hole(body, counter_d, depth=depth, on=top)
    s3d.hole(body, counter_d, depth=depth, on=bottom)
    return body


def hollow_tube(name):
    ob = s3d.extrude(name, s3d.circle(50.04), 111.13, both=True)
    s3d.hole(ob, 40.89)
    return s3d.at(ob)


def hex_nut(name, across_corners=11, thickness=3.18, bore_d=6.35):
    outer = s3d.extrude(name, s3d.polygon(6, across_corners), thickness, both=True)
    outer = s3d.transform(outer, rx=90)
    bore_frame = s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(outer, bore_d, on=bore_frame)
    return outer


def mounting_bolt(name, shaft_d=6.35, shaft_l=25.4, head_w=11, head_l=6.36):
    head = s3d.extrude("head", s3d.polygon(6, head_w), head_l, both=True)
    head = s3d.at(head, rx=90, y=-12.7)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, rx=90, y=3.18)
    s3d.join(head, shaft)
    return head


def sliding_roller(name, body_d=27.43, body_len=6.35, nose_d=15.88, nose_len=3.18, bore_d=6.35):
    start_x = -(body_len + nose_len) / 2
    nose_x = (body_len - nose_len) / 2
    total_len = body_len + nose_len
    body = s3d.at(s3d.cylinder("body", body_d, body_len), x=start_x, ry=90)
    nose = s3d.at(s3d.cylinder("nose", nose_d, nose_len), x=nose_x, ry=90)
    roller = s3d.join(body, nose)
    bore = s3d.at(s3d.cylinder("bore_tool", bore_d, total_len), x=start_x, ry=90)
    return s3d.cut(roller, bore)
