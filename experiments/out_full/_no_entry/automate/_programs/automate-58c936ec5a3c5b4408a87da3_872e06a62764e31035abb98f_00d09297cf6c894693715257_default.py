import math
import sand3d as s3d


def extrusion_roller_assembly():
    part_1515_1_cl = part_1515_1_cl_body()
    outer_roller = roller(part_1515_1_cl, "outer_roller", z=407.76, rz=-90.36)
    inner_roller = spinning_roller(outer_roller, "inner_roller", z=-13.54, rz=-179.64)
    return s3d.assembly("extrusion_roller_assembly", part_1515_1_cl, outer_roller, inner_roller)


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_roller = s3d.at(outer_roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", outer_roller, frame, kind="continuous")
    return outer_roller


def spinning_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_roller = s3d.at(inner_roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", inner_roller, frame, kind="continuous")
    return inner_roller


def part_1515_1_cl_body():
    aluminum_extrusion_piece = aluminum_extrusion("part_1515_1_cl_aluminum_extrusion")
    aluminum_extrusion_piece = s3d.transform(aluminum_extrusion_piece, z=275)
    return s3d.group("part_1515_1_cl_body", aluminum_extrusion_piece)


def outer_roller_body(name):
    roller_wheel_1 = s3d.transform(roller_wheel(f"{name}_roller_wheel_1"), z=-8.5, rx=90)
    roller_wheel_2 = s3d.transform(roller_wheel(f"{name}_roller_wheel_2"), z=-2.5, rx=90)
    spacer_ring_piece = s3d.transform(spacer_ring(f"{name}_spacer_ring"), z=-5.5, rx=90)
    flanged_roller_piece = s3d.transform(flanged_roller(f"{name}_flanged_roller"), z=-7, ry=-90)
    return s3d.group(name, roller_wheel_1, roller_wheel_2, spacer_ring_piece, flanged_roller_piece)


def inner_roller_body(name):
    roller_wheel_1 = s3d.transform(roller_wheel(f"{name}_roller_wheel_1"), z=-8.5, rx=90)
    flanged_roller_piece = s3d.transform(flanged_roller(f"{name}_flanged_roller"), z=-7, ry=-90)
    roller_wheel_2 = s3d.transform(roller_wheel(f"{name}_roller_wheel_2"), z=-2.5, rx=90)
    spacer_ring_piece = s3d.transform(spacer_ring(f"{name}_spacer_ring"), z=-5.5, rx=90)
    return s3d.group(name, roller_wheel_1, flanged_roller_piece, roller_wheel_2, spacer_ring_piece)


def roller_wheel(
    name,
    diameter=16,
    width=5,
    bore_d=5,
    recess_d=14,
    hub_d=7,
    recess_depth=0.5,
    edge_r=0.38,
    cavity_d=10.4,
    cavity_r=1.75,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), width, both=True)
    wheel = s3d.fillet(wheel, edge_r, edges="top")
    wheel = s3d.fillet(wheel, edge_r, edges="bottom")
    wheel = s3d.hole(wheel, bore_d, on=s3d.bbox(wheel, "+Z"))
    wheel = face_recess(wheel, recess_d, hub_d, recess_depth, "+Z")
    wheel = face_recess(wheel, recess_d, hub_d, recess_depth, "-Z")
    wheel = internal_race(wheel, cavity_d, cavity_r)
    return s3d.at(wheel, rx=90)


def face_recess(wheel, diameter, hub, depth, face):
    tool = s3d.extrude("annular_recess", s3d.circle(diameter), depth)
    tool = s3d.hole(tool, hub, on=tool.face("top"))
    tool = s3d.at(tool, on=s3d.bbox(wheel, face), z=-depth)
    return s3d.cut(wheel, tool)


def internal_race(wheel, diameter, radius):
    tool = s3d.at(s3d.torus("internal_race", diameter, radius * 2), z=-radius)
    return s3d.cut(wheel, tool)


def flanged_roller(name, length=11.2, flange_d=21, bore_d=14, body_bore_d=15.95, shaft_d=17.5, pitch=9.9):
    half = length / 2
    outer = flange_d / 2
    body = shaft_d / 2
    inner = body_bore_d / 2
    shoulder = pitch / 2
    profile = [
        (bore_d / 2, -half),
        (10.2, -half),
        (outer, -5.3),
        (outer, -4.3),
        (10.2, -4),
        (body, -4),
        (body, 4),
        (outer, 4.3),
        (outer, 5.3),
        (10.2, half),
        (inner, half),
        (inner, 4.55),
        (8.475, half),
        (inner, 4.55),
        (inner, -4),
        (bore_d / 2, -4),
    ]
    roller = s3d.at(s3d.revolve(name, profile), ry=90)
    return roller


def aluminum_extrusion(name, width=38.1, length=550, bore=6.65):
    body = s3d.extrude(name, s3d.rect(width, width, r=2.5), length, both=True)
    s3d.hole(body, bore, on=(0, 0))
    slot_width = width * 0.24
    depth = width * 0.31
    top = s3d.at(
        s3d.extrude("slot_top", s3d.rect(slot_width, depth, r=1.5), length, both=True),
        y=width / 2 - depth / 2,
    )
    bottom = s3d.transform(s3d.copy(top), mirror="y")
    right = s3d.at(
        s3d.extrude("slot_right", s3d.rect(depth, slot_width, r=1.5), length, both=True),
        x=width / 2 - depth / 2,
    )
    left = s3d.transform(s3d.copy(right), mirror="x")
    s3d.cut(body, top, bottom, right, left)
    return body


def spacer_ring(name):
    ob = s3d.extrude(name, s3d.circle(10.0), 1.0, both=True)
    s3d.hole(ob, 5.0)
    return s3d.at(ob, rx=90)
