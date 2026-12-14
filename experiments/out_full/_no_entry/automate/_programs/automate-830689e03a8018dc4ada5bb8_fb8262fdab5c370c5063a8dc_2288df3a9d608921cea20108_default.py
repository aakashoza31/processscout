import math
import sand3d as s3d


def belt_anchor_guide():
    root = belt_anchor_bracket_body()
    carriage = crossbar(root, "crossbar_carriage", x=-32, z=12, rx=90)
    return s3d.assembly("belt_anchor_guide", root, carriage, belt_anchor_bracket=root, crossbar_carriage=carriage)


def crossbar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(crossbar_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-14, 14))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def belt_anchor_bracket_body():
    fixed_crossbar = s3d.transform(rod_y("fixed_crossbar_piece"), x=32, y=0, z=12, rx=0, ry=0, rz=0)
    lower_guide_rail = s3d.transform(rod_x("lower_guide_rail_piece"), x=0, y=-85, z=12, rx=0, ry=0, rz=0)
    plate1 = s3d.transform(anchor_plate("anchor_plate_1_piece"), x=-57, y=0.2, z=2, rx=180, ry=0, rz=0)
    bracket = s3d.transform(anchor_bracket("anchor_bracket_piece"), x=-37, y=0, z=12, rx=0, ry=0, rz=0)
    upper_guide_rail = s3d.transform(rod_x("upper_guide_rail_piece"), x=0, y=85, z=12, rx=0, ry=0, rz=0)
    plate2 = s3d.transform(anchor_plate("anchor_plate_2_piece"), x=-17, y=0.2, z=2, rx=180, ry=0, rz=0)
    return s3d.group(
        "belt_anchor_bracket_body", fixed_crossbar, lower_guide_rail, plate1, bracket, upper_guide_rail, plate2
    )


def crossbar_carriage_body(name):
    piece = s3d.transform(sliding_crossbar(f"{name}_piece"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def rod_y(name, d=9.27, length=150):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def rod_x(name, d=8, length=300):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def sliding_crossbar(name, d=9.27, length=150):
    return rod_y(name, d, length)


def anchor_plate(
    name,
    w=30,
    d=35,
    t=4,
    corner=11,
    bore_d=2,
    hole_pitch=25,
    nut_d=5.5,
    relief=1.5,
    groove_w=1.2,
    groove_pitch=2,
    groove_length=12,
):
    plate = s3d.extrude(name, s3d.rect(w, d, chamfer=corner), t, both=True)
    limit = s3d.extrude("round ends", s3d.circle(d), t, both=True)
    plate = s3d.intersect(plate, limit)
    plate = nut_seats(plate, bore_d, hole_pitch, nut_d, t - relief)
    plate = serrations(plate, w, groove_length, groove_w, groove_pitch, relief, t)
    return plate


def nut_seats(plate, bore_d, pitch, nut_d, depth):
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    s3d.pocket(plate, s3d.polygon(6, nut_d), depth=depth, on=s3d.grid(1, 2, 0, pitch, on=plate.face("top")))
    return plate


def serrations(plate, width, length, groove_w, pitch, depth, thickness):
    tool = s3d.extrude("grooves", s3d.rect(groove_w, length), depth)
    tool = s3d.at(tool, on=s3d.grid(int(width / pitch), 1, pitch), z=-thickness / 2)
    return s3d.cut(plate, tool)


def anchor_bracket(
    name,
    w=70,
    d=65,
    h=21.12,
    barrel_d=16,
    bore_d=9.27,
    plate_t=5,
    arc_r=50,
    arc_x=10.01,
    arc_y=15.78,
    root_r=3,
    hole_pitch_r=23.69,
):
    base_z = -barrel_d / 2
    top_z = base_z + plate_t
    end_y = math.sqrt(arc_r**2 - (w / 2 + arc_x) ** 2) - arc_y
    left_top = arc_x - math.sqrt(arc_r**2 - (d / 2 + arc_y) ** 2)
    right_top = barrel_d / 2 + plate_t
    start = math.degrees(math.atan2(end_y + arc_y, -w / 2 - arc_x))
    end = math.degrees(math.atan2(d / 2 + arc_y, left_top - arc_x))
    outline = s3d.poly(
        [
            (-w / 2, -end_y),
            (-w / 2, end_y),
            s3d.arc(center=(arc_x, -arc_y), r=arc_r, start=start, end=end),
            (right_top, d / 2),
            (w / 2, end_y),
            (w / 2, -end_y),
            (right_top, -d / 2),
            (left_top, -d / 2),
            s3d.arc(center=(arc_x, arc_y), r=arc_r, start=-end, end=-start),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=base_z)
    plate = add_barrel(plate, d, plate_t, barrel_d, root_r, top_z)
    s3d.hole(plate, bore_d, on=s3d.Frame((plate_t, d / 2, 0), (0, 1, 0)))
    s3d.hole(
        plate, 2, depth=plate_t, on=s3d.ring(4, hole_pitch_r, start=math.degrees(math.atan2(13, 19.8))).move(z=top_z)
    )
    return plate


def add_barrel(plate, length, center_x, diameter, r, top_z):
    radius = diameter / 2
    left = center_x - radius - r
    right = center_x + radius + r
    profile = s3d.poly(
        [
            (left, top_z),
            s3d.arc(center=(left, 0), r=r, start=270, end=360),
            s3d.arc(center=(center_x, 0), r=radius, start=180, end=0),
            s3d.arc(center=(right, 0), r=r, start=180, end=270),
        ]
    )
    rib = s3d.at(s3d.extrude("barrel", profile, length, both=True), rx=90)
    return s3d.join(plate, rib)
