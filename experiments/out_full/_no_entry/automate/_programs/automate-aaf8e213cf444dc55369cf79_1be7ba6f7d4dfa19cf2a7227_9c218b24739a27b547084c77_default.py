import math
import sand3d as s3d


def linear_guide():
    part_c = part_c_body()
    part_b_body = axle(part_c, "part_b_body", x=0.04, y=-33.53, z=16.66, rx=-90)
    bearing_cage = cage(part_c, "bearing_cage", x=0.04, y=-42.63, z=16.66, rx=90)
    retainer = spinning_retainer(bearing_cage, "retainer", z=5)
    return s3d.assembly("linear_guide", part_c, part_b_body, bearing_cage, retainer)


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body_obj = s3d.at(part_b_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body_obj, frame, kind="continuous")
    return body_obj


def cage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body_obj = s3d.at(bearing_cage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body_obj, frame, kind="continuous")
    return body_obj


def spinning_retainer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body_obj = s3d.at(retainer_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body_obj, frame, kind="continuous")
    return body_obj


def part_c_body():
    bearing = s3d.transform(bearing_housing("part_c_body_bearing_housing"), x=0.04, y=-43.08, z=31)
    washer_piece = s3d.transform(washer("part_c_body_washer"), x=0.04, y=-41.63, z=16.66)
    base = s3d.transform(guide_base("part_c_body_guide_base"), x=0.04, y=16.47, z=45.21)
    return s3d.group("part_c_body", bearing, washer_piece, base)


def part_b_body(name):
    piece = s3d.transform(part_b(f"{name}_piece"), z=-16.5, rx=90)
    return s3d.group(name, piece)


def bearing_cage_body(name):
    piece = s3d.transform(ball_cage(f"{name}_piece"), z=2.5, rx=90)
    return s3d.group(name, piece)


def retainer_body(name):
    piece = s3d.transform(washer(f"{name}_piece"), z=1, rx=90, rz=33.16)
    return s3d.group(name, piece)


def bearing_housing(
    name,
    width=35,
    depth=19.1,
    height=60.69,
    upper_width=33.06,
    shoulder_z=2.33,
    mount_pitch=16.12,
    mount_z=16.13,
    mount_d=6,
    bearing_z=-14.35,
    bearing_d=24,
    bore_d=10,
    seat_depth=12,
):
    lower = s3d.at(s3d.extrude(name, s3d.rect(width, depth), height / 2 + shoulder_z), z=-height / 2)
    upper = s3d.at(s3d.extrude("upper", s3d.rect(upper_width, depth), height / 2 - shoulder_z), z=shoulder_z)
    housing = s3d.join(lower, upper)
    housing = mounting_holes(housing, depth, mount_pitch, mount_z, mount_d)
    return bearing_seat(housing, depth, bearing_z, bearing_d, bore_d, seat_depth)


def mounting_holes(ob, depth, pitch, z, diameter):
    frame = s3d.Frame((0, -depth / 2, z), (0, -1, 0))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def bearing_seat(ob, depth, z, diameter, bore, seat_depth):
    frame = s3d.Frame((0, -depth / 2, z), (0, -1, 0))
    return s3d.hole(ob, bore, on=frame, cbore=(diameter, seat_depth))


def washer(name):
    ob = s3d.extrude(name, s3d.circle(24.0), 2.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, rx=90)


def part_b(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 33.0, both=True), rx=90)


def ball_cage(name, d=24, thickness=5, bore=10, hole_d=4, pitch_radius=8, count=10):
    plate = s3d.extrude(name, s3d.circle(d), thickness, both=True)
    cage_bores(plate, bore, hole_d, pitch_radius, count)
    return s3d.at(plate, rx=90)


def cage_bores(plate, bore, hole_d, pitch_radius, count):
    face = plate.face("top")
    s3d.hole(plate, bore, on=face)
    s3d.hole(plate, hole_d, on=s3d.ring(count, pitch_radius, start=90, on=face))


def guide_base(
    name,
    w=154.02,
    d=100,
    h=32.28,
    slot_outer=42.38,
    slot_inner=16.53,
    lip=5,
    slot_step=6,
    shoulder_z=-2.12,
    foot_half=57.51,
    bore_d=6,
    bore_pitch=16.12,
    bore_z=1.92,
):
    top = h / 2
    ledge = top - slot_step
    floor = ledge - slot_step
    neck = foot_half - (top + shoulder_z)
    outline = [
        (-w / 2, top),
        (-slot_outer + lip, top),
        (-slot_outer + lip, ledge),
        (-slot_outer, ledge),
        (-slot_outer, floor),
        (-slot_inner, floor),
        (-slot_inner, ledge),
        (-slot_inner - lip, ledge),
        (-slot_inner - lip, top),
        (0, top),
        (0, -top),
        (-foot_half, -top),
        (-neck, shoulder_z),
        (-w / 2, shoulder_z),
    ]
    half = s3d.extrude(name, s3d.poly(outline), d, both=True)
    half = s3d.at(half, rx=90)
    body = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    drill_guides(body, d, bore_d, bore_pitch, bore_z)
    return body


def drill_guides(body, length, diameter, pitch, height):
    frame = s3d.Frame((0, -length / 2, height), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=frame))
