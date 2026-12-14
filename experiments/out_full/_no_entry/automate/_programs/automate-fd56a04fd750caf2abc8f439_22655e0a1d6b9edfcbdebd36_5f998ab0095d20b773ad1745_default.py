import math
import sand3d as s3d


def roller_conveyor():
    part_b = part_b_body()
    left_roller_rotor = roller_rotor(part_b, "left_roller_rotor")
    right_roller_rotor = roller_rotor(part_b, "right_roller_rotor", side=-1)
    return s3d.assembly("roller_conveyor", part_b, left_roller_rotor, right_roller_rotor)


def roller_rotor(parent, name, side=1):
    frame = s3d.local(parent, 76 * side, 125, 21, -90, 0, 0)
    rotor = s3d.at(roller_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def part_b_body():
    side_rail_1 = side_rail("side_rail_1")
    side_rail_1 = s3d.transform(side_rail_1, x=-176, y=0, z=21)
    end_rail_1 = end_rail("end_rail_1")
    end_rail_1 = s3d.transform(end_rail_1, x=0, y=146, z=21)
    corner_connector_1 = s3d.transform(corner_connector("corner_connector_1"), x=-176, y=-146, z=21, rz=90)
    corner_connector_2 = s3d.transform(corner_connector("corner_connector_2"), x=176, y=146, z=21, rz=-90)
    corner_connector_3 = s3d.transform(corner_connector("corner_connector_3"), x=176, y=-146, z=21, rz=180)
    corner_connector_4 = s3d.transform(corner_connector("corner_connector_4"), x=-176, y=146, z=21)
    side_rail_2 = s3d.transform(side_rail("side_rail_2"), x=176, y=0, z=21)
    end_rail_2 = s3d.transform(end_rail("end_rail_2"), x=0, y=-146, z=21)
    return s3d.group(
        "part_b_body",
        side_rail_1,
        end_rail_1,
        corner_connector_1,
        corner_connector_2,
        corner_connector_3,
        corner_connector_4,
        side_rail_2,
        end_rail_2,
    )


def roller_rotor_body(name):
    piece = conveyor_roller(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-125, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def side_rail(name):
    ob = s3d.extrude(name, s3d.circle(40.0), 250.0, both=True)
    s3d.hole(ob, 37.0)
    return s3d.at(ob, rx=90)


def end_rail(name):
    ob = s3d.extrude(name, s3d.circle(40.0), 310.0, both=True)
    s3d.hole(ob, 37.0)
    return s3d.at(ob, ry=90)


def corner_connector(name, w=42, bore_d=40, shaft_d=20, bore_depth=35):
    radius = shaft_d / 2
    outline = s3d.poly(
        [
            (-w / 2, -w / 2),
            (w / 2, -w / 2),
            (w / 2, w / 2),
            (-w / 2 + radius, w / 2),
            s3d.arc(center=(-w / 2 + radius, w / 2 - radius), r=radius, start=90, end=180),
            (-w / 2, -w / 2),
        ]
    )
    body = s3d.extrude(name, outline, w, both=True)
    connector_bores(body, bore_d, bore_depth, w)
    return body


def connector_bores(body, diameter, depth, width):
    inset = width - depth
    s3d.hole(body, diameter, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)), depth=depth)
    s3d.hole(body, diameter, on=s3d.Frame((0, -width / 2, 0), normal=(0, -1, 0)), depth=depth)


def conveyor_roller(name, diameter=40, length=245, bore_diameter=37):
    outer = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    inner = s3d.at(s3d.extrude("bore", s3d.circle(bore_diameter), length - 15, both=True), rx=90, y=2.5)
    roller = s3d.cut(outer, inner)
    slot = s3d.at(s3d.box("longitudinal_opening", 12, length - 15, 10), x=18, y=2.5)
    s3d.cut(roller, slot)
    return roller
