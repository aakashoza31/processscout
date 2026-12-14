import math
import sand3d as s3d


def rotary_spindle():
    stationary_mount = stationary_mount_body()
    rotating_spindle_carrier = spindle(
        stationary_mount, "rotating_spindle_carrier", x=60.99, y=-60.4, z=44.17, rx=-90, ry=0.18, rz=90
    )
    return s3d.assembly(
        "rotary_spindle", stationary_mount, rotating_spindle_carrier, rotating_spindle_carrier=rotating_spindle_carrier
    )


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_spindle_carrier = s3d.at(rotating_spindle_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_spindle_carrier, frame, kind="continuous")
    return rotating_spindle_carrier


def stationary_mount_body():
    hex_nut_1 = s3d.transform(hex_nut("hex_nut_1"), x=24.49, y=-60.4, z=44.17, rx=-0.18)
    hex_nut_2 = s3d.transform(hex_nut("hex_nut_2"), x=-12.51, y=-60.4, z=44.17, rx=-0.18)
    mounting_bracket_piece = s3d.transform(mounting_bracket("mounting_bracket"), x=5.99, y=-60.44, z=30.83, rx=-90.18)
    shoulder_bolt_1 = s3d.transform(shoulder_bolt("shoulder_bolt_1"), x=44.49, y=-60.4, z=44.17, rx=-0.18)
    return s3d.group("stationary_mount", hex_nut_1, hex_nut_2, mounting_bracket_piece, shoulder_bolt_1)


def rotating_spindle_carrier_body(name):
    front_washer_piece = s3d.transform(
        front_washer(f"{name}_front_washer"), x=109.27, y=-87.53, z=20.5, ry=90, rz=-38.7
    )
    spindle_housing_piece = s3d.transform(
        spindle_housing(f"{name}_spindle_housing"), x=109.27, y=-87.53, z=52, rx=180, rz=51.3
    )
    spindle_shaft_piece = s3d.transform(
        spindle_shaft(f"{name}_spindle_shaft"), x=109.27, y=-87.53, z=61, ry=90, rz=-38.7
    )
    rear_washer_piece = s3d.transform(rear_washer(f"{name}_rear_washer"), x=109.27, y=-87.53, z=86.5, ry=90, rz=-38.7)
    hex_nut_piece = s3d.transform(hex_nut(f"{name}_hex_nut"), x=109.27, y=-87.53, z=123.5, ry=90, rz=51.3)
    shoulder_bolt_piece = s3d.transform(shoulder_bolt(f"{name}_shoulder_bolt"), z=91.5, ry=-90, rz=-38.7)
    shaft_sleeve_piece = s3d.transform(
        shaft_sleeve(f"{name}_shaft_sleeve"), x=109.27, y=-87.53, z=36.49, ry=90, rz=-38.7
    )
    support_yoke_piece = s3d.transform(support_yoke(f"{name}_support_yoke"), x=57.75, y=-46.26, z=54, ry=90, rz=-38.7)
    return s3d.group(
        name,
        front_washer_piece,
        spindle_housing_piece,
        spindle_shaft_piece,
        rear_washer_piece,
        hex_nut_piece,
        shoulder_bolt_piece,
        shaft_sleeve_piece,
        support_yoke_piece,
    )


def front_washer(name):
    return tube(name, d=48, length=3, bore=19)


def rear_washer(name):
    return tube(name, d=48, length=3, bore=19)


def shaft_sleeve(name):
    return tube(name, d=26.9, length=53, bore=19)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def spindle_housing(
    name,
    outer_d=82,
    height=66,
    hub_d=44,
    bore_d=26.9,
    round_r=3,
    lower_floor=-13.8,
    upper_floor=-1.8,
    lower_angle=5.95,
    inner_angle=3.6,
    outer_angle=3.29,
):
    r = outer_d / 2
    bottom = -height / 2
    top = height / 2
    hub_top = top - round_r
    lower_lip = 75.41 / 2
    upper_lip = 75.67 / 2
    lower_hub = 53.41 / 2
    upper_hub = 53.63 / 2
    lower_rim = 60.59 / 2
    upper_rim = 60.33 / 2
    outline = s3d.poly(
        [
            (r, bottom + round_r),
            (r, top - round_r),
            s3d.arc(center=(r - round_r, top - round_r), r=round_r, start=0, end=90),
            (upper_lip, top),
            s3d.arc(center=(upper_lip, top - round_r), r=round_r, start=90, end=180 - outer_angle),
            tangent_point(upper_rim, upper_floor + round_r, round_r, -outer_angle),
            s3d.arc(center=(upper_rim, upper_floor + round_r), r=round_r, start=-outer_angle, end=-90),
            (upper_hub, upper_floor),
            s3d.arc(center=(upper_hub, upper_floor + round_r), r=round_r, start=270, end=180 + inner_angle),
            (hub_d / 2, hub_top),
            (bore_d / 2, hub_top),
            (bore_d / 2, bottom),
            (hub_d / 2, bottom),
            tangent_point(lower_hub, lower_floor - round_r, round_r, 180 - lower_angle),
            s3d.arc(center=(lower_hub, lower_floor - round_r), r=round_r, start=180 - lower_angle, end=90),
            (lower_rim, lower_floor),
            s3d.arc(center=(lower_rim, lower_floor - round_r), r=round_r, start=90, end=lower_angle),
            tangent_point(lower_lip, bottom + round_r, round_r, 180 + lower_angle),
            s3d.arc(center=(lower_lip, bottom + round_r), r=round_r, start=180 + lower_angle, end=270),
            (r - round_r, bottom),
            s3d.arc(center=(r - round_r, bottom + round_r), r=round_r, start=270, end=360),
        ]
    )
    return s3d.revolve(name, outline)


def tangent_point(radius, height, fillet_r, angle):
    return (radius + fillet_r * math.cos(math.radians(angle)), height + fillet_r * math.sin(math.radians(angle)))


def spindle_shaft(
    name,
    length=134,
    main_d=19,
    end_d=22,
    tip_d=16,
    main_length=70,
    end_length=25,
    tip_length=39,
    bore_d=10,
    bore_depth=44,
    cross_d=8.3,
    cross_x=30,
):
    shoulder = length / 2 - end_length
    tip_shoulder = -length / 2 + tip_length
    body = s3d.at(s3d.extrude(name, s3d.circle(main_d), main_length, both=True), x=(shoulder + tip_shoulder) / 2, ry=90)
    large = s3d.at(
        s3d.extrude("large_end", s3d.circle(end_d), end_length, both=True), x=(length - end_length) / 2, ry=90
    )
    left = s3d.at(
        s3d.extrude("left_end", s3d.circle(tip_d), tip_length, both=True), x=-(length - tip_length) / 2, ry=90
    )
    body = s3d.join(body, large, left)
    body = axial_bore(body, bore_d, bore_depth, length / 2)
    body = cross_bore(body, cross_d, cross_x, main_d / 2)
    return body


def axial_bore(body, diameter, depth, end_x):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((end_x, 0, 0), normal=(1, 0, 0)))


def cross_bore(body, diameter, x, top):
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, top)))


def hex_nut(name, length=9, width=24, height=24, flat_width=13.2, bore_d=16):
    body = hexagonal_blank(name, length, width, height, flat_width)
    return bore(body, bore_d)


def hexagonal_blank(name, length, width, height, flat_width):
    outline = s3d.poly(
        [
            (width / 2, 0),
            (flat_width / 2, height / 2),
            (-flat_width / 2, height / 2),
            (-width / 2, 0),
            (-flat_width / 2, -height / 2),
            (flat_width / 2, -height / 2),
        ]
    )
    return s3d.extrude(name, outline, length, both=True, on=s3d.Frame(normal=(1, 0, 0)))


def bore(body, diameter):
    return s3d.hole(body, diameter, on=body.face("+X"))


def mounting_bracket(
    name, w=70, d=60, h=100, t=12, ear_d=32, ear_bore=16, tip_d=24, tip_bore=12.5, y_offset=0.66, crown_angle=40
):
    back_y = d / 2 + y_offset
    ear_y = back_y - d + ear_d / 2
    shoulder = ear_d / 2
    tip_pitch = h - tip_d
    profile = s3d.poly(
        [
            (-w / 2, -shoulder),
            s3d.arc(center=(0, -tip_pitch / 2), r=tip_d / 2, start=180 + crown_angle, end=360 - crown_angle),
            (w / 2, -shoulder),
            (w / 2, shoulder),
            s3d.arc(center=(0, tip_pitch / 2), r=tip_d / 2, start=crown_angle, end=180 - crown_angle),
            (-w / 2, shoulder),
        ]
    )
    plate = s3d.extrude(name, profile, t)
    plate = s3d.at(plate, rx=90, y=back_y)
    plate = mounting_holes(plate, tip_bore, tip_pitch, back_y)
    ear = fork_ear("ear", t, ear_d, ear_bore, ear_y, back_y - t, w / 2 - t)
    return s3d.join(plate, ear, s3d.transform(s3d.copy(ear), mirror="x"))


def mounting_holes(ob, diameter, pitch, y):
    face = s3d.Frame(origin=(0, y, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, on=s3d.grid(nx=1, ny=2, py=pitch, on=face))


def fork_ear(name, t, diameter, bore, y, end_y, x):
    r = diameter / 2
    outline = s3d.poly([(end_y, -r), (y, -r), s3d.arc(center=(y, 0), r=r, start=270, end=90), (end_y, r)])
    plane = s3d.Frame(origin=(x, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    ob = s3d.extrude(name, outline, t, on=plane)
    return s3d.hole(ob, bore, on=s3d.Frame(origin=(x + t, y, 0), normal=(1, 0, 0)))


def shoulder_bolt(name, length=43, head_d=22, head_l=5, shaft_d=12, shaft_l=18, mid_d=16, mid_l=20, slot_w=5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=-length / 2 + shaft_l / 2, ry=90)
    middle = s3d.at(
        s3d.extrude("middle", s3d.circle(mid_d), mid_l, both=True), x=-length / 2 + shaft_l + mid_l / 2, ry=90
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), x=length / 2 - head_l / 2, ry=90)
    bolt = s3d.join(shaft, middle, head)
    return screwdriver_slot(bolt, head_d, slot_w, head_l / 2)


def screwdriver_slot(bolt, width, gap, depth):
    return s3d.pocket(bolt, s3d.rect(width, gap), depth=depth, on=s3d.bbox(bolt, "+X"))


def support_yoke(
    name,
    width=120,
    depth=48,
    height=180,
    upper_length=25,
    lower_length=19,
    lower_d=32,
    upper_bore=22,
    lower_bore=16,
    rail_thickness=10,
    bridge_top=-18,
    bridge_bottom=-48,
    flange=4,
):
    upper_z = height / 2 - depth / 2
    lower_z = -height / 2 + lower_d / 2
    upper_x = (width - upper_length) / 2
    lower_x = upper_x - (upper_length - lower_length) / 2
    rail = s3d.loft(
        name,
        s3d.station(lower_z + lower_d / 2 - flange, rail_thickness, lower_d, x=lower_x),
        s3d.station(bridge_bottom, rail_thickness, lower_d + flange, x=lower_x),
        s3d.station(0, rail_thickness, depth - rail_thickness, x=lower_x),
        s3d.station(upper_z - depth / 2 + flange, rail_thickness, depth - flange, x=lower_x),
    )
    opposite = s3d.transform(s3d.copy(rail), mirror="x")
    bridge = crossbar(upper_x * 2 - rail_thickness, lower_d, bridge_bottom, bridge_top, flange)
    upper = end_eye("upper", depth, upper_length, upper_bore, upper_x, upper_z)
    upper_left = end_eye("upper_left", depth, upper_length, lower_bore, -upper_x, upper_z)
    lower = end_eye("lower", lower_d, lower_length, lower_bore, lower_x, lower_z)
    lower_left = s3d.transform(s3d.copy(lower), mirror="x")
    return s3d.join(rail, opposite, bridge, upper, upper_left, lower, lower_left)


def end_eye(name, diameter, length, bore, x, z):
    eye = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90, x=x, z=z)
    return s3d.hole(eye, bore, on=s3d.bbox(eye, "+X"))


def crossbar(length, depth, bottom, top, thickness):
    web = s3d.at(s3d.extrude("web", s3d.rect(length, thickness), top - bottom, both=True), z=(top + bottom) / 2)
    flange_top = s3d.at(
        s3d.extrude("flange", s3d.rect(length, depth, r=thickness / 2), thickness, both=True), z=top - thickness / 2
    )
    flange_bottom = s3d.at(s3d.copy(flange_top), z=bottom + thickness / 2)
    return s3d.join(web, flange_top, flange_bottom)
