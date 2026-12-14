import math
import sand3d as s3d


def ladder():
    left_rail = left_rail_body()
    top_rung = ladder_rung(left_rail, "top_rung", x=0.04, y=1.65, z=464.38, ry=-90)
    upper_rung = ladder_rung(left_rail, "upper_rung", x=0.04, y=43.06, z=618.93, ry=-90)
    middle_rung = ladder_rung(left_rail, "middle_rung", x=0.04, y=84.47, z=773.48, ry=90)
    lower_rung = ladder_rung(left_rail, "lower_rung", x=0.04, y=-81.17, z=155.29, ry=-90)
    bottom_rung = ladder_rung(left_rail, "bottom_rung", x=0.04, y=-39.76, z=309.83, ry=90)
    right_rail = rail(middle_rung, "right_rail", z=-175, rz=90)
    return s3d.assembly("ladder", left_rail, top_rung, upper_rung, middle_rung, lower_rung, bottom_rung, right_rail)


def ladder_rung(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rung = s3d.at(
        rung_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", rung, frame, kind="continuous")
    return rung


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    side_rail = s3d.at(right_rail_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", side_rail, frame, kind="continuous")
    return side_rail


def left_rail_body():
    side_rail_1 = side_rail("side_rail_1")
    side_rail_1 = s3d.transform(side_rail_1, x=152.54, y=-0.01, z=467.97)
    return s3d.group("left_rail", side_rail_1)


def rung_body(name):
    rung_piece = rung(f"{name}_piece")
    rung_piece = s3d.transform(rung_piece, x=0, y=0, z=0, ry=90)
    return s3d.group(name, rung_piece)


def right_rail_body(name):
    side_rail_piece = side_rail(f"{name}_piece")
    side_rail_piece = s3d.transform(side_rail_piece, x=-84.48, y=-305.51, z=22.5, ry=-90, rz=-90)
    return s3d.group(name, side_rail_piece)


def side_rail(name, thickness=45, height=936, width=278.51, hole_d=22, pitch=160, slope=15):
    r = thickness / 2
    low_y = -width / 2 + r
    low_z = -height / 2 + r
    high_y = width / 2
    high_z = height / 2 - thickness
    a = math.radians(slope)
    left_low = (low_y - r * math.cos(a), low_z + r * math.sin(a))
    left_high = (high_y - thickness * math.cos(a), high_z + thickness * math.sin(a))
    right_low = (low_y + r * math.cos(a), low_z - r * math.sin(a))
    outline = s3d.poly(
        [
            left_low,
            left_high,
            s3d.arc(center=(high_y, high_z), r=thickness, start=180 - slope, end=90),
            (high_y, high_z),
            right_low,
            s3d.arc(center=(low_y, low_z), r=r, start=-slope, end=-180 - slope),
        ]
    )
    rail = s3d.extrude(name, outline, thickness, both=True)
    rail = drill_rail(rail, hole_d, pitch, a, (1.66, -3.59))
    return s3d.at(rail, rx=90, rz=90)


def drill_rail(rail, diameter, pitch, angle, centre):
    frames = s3d.grid(1, 5, 0, pitch, on=s3d.Frame((centre[0], centre[1], 0)).turn(rz=-math.degrees(angle)))
    return s3d.hole(rail, diameter, on=frames)


def rung(name):
    return s3d.at(s3d.extrude(name, s3d.circle(22.0), 350.0, both=True), ry=90)
