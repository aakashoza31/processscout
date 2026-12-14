import math
import sand3d as s3d


def linear_rail_guide():
    rear_carriage = rear_carriage_body()
    rail_frame = s3d.local(rear_carriage, -0.03, -100.02, 17.99, -90, 0, 180)
    rail = s3d.at(rail_body("rail"), on=rail_frame)
    s3d.joint("rail_slide", rail, rail_frame, kind="prismatic", range=(-40, 40))
    front_frame = s3d.local(rail, 0, 0, -100, 0, 0, 0)
    front_carriage = s3d.at(front_carriage_body("front_carriage"), on=front_frame)
    s3d.joint("front_carriage_slide", front_carriage, front_frame, kind="prismatic", range=(-180, 180))
    return s3d.assembly(
        "linear_rail_guide", rear_carriage, rail, front_carriage, rail=rail, front_carriage=front_carriage
    )


def sliding_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(rail_body(f"{name}_rail"), on=frame)
    s3d.joint(f"{name}_rail_slide", rail, frame, kind="prismatic", range=(-40, 40))
    return rail


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(front_carriage_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_front_carriage_slide", carriage, frame, kind="prismatic", range=(-180, 180))
    return carriage


def rear_carriage_body():
    piece = s3d.at(rail_carriage("rail_carriage_1"), x=-0.03, y=-100.02, z=20.99)
    return s3d.group("rear_carriage", piece)


def rail_body(name):
    piece = s3d.transform(guide_rail(f"{name}_piece"), y=6.5, z=-100, rx=90)
    return s3d.group(name, piece)


def front_carriage_body(name):
    piece = s3d.transform(rail_carriage(f"{name}_piece"), y=-3, rx=90)
    return s3d.group(name, piece)


def rail_carriage(name, width=36, length=40, height=24, bore_d=12, edge_r=1, bore_z=-3, flank_angle=40):
    body = s3d.at(s3d.extrude(name, s3d.rect(width, height, r=edge_r), length, both=True), rx=90)
    body = rail_bore(body, bore_d, length, bore_z)
    body = rail_opening(body, length, height, bore_d, bore_z, edge_r, flank_angle)
    return body


def rail_bore(body, diameter, length, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, -length / 2, z), (0, -1, 0)))


def rail_opening(body, length, height, diameter, bore_z, radius, angle):
    a = math.radians(angle)
    x = diameter / 4
    z = bore_z - math.sqrt((diameter / 2) ** 2 - x**2)
    bottom = -height / 2
    center_z = bottom + radius
    center_x = x + (z - center_z) * math.tan(a) + radius / math.cos(a)
    outline = s3d.poly(
        [
            (-x, z),
            (x, z),
            s3d.arc(center=(center_x, center_z), r=radius, start=180 + angle, end=270),
            (center_x, bottom - radius),
            (-center_x, bottom - radius),
            (-center_x, bottom),
            s3d.arc(center=(-center_x, center_z), r=radius, start=270, end=360 - angle),
        ]
    )
    tool = s3d.at(s3d.extrude("opening", outline, length, both=True), rx=90)
    return s3d.cut(body, tool)


def guide_rail(name, width=32, length=400, height=23, shaft_d=10):
    half = width / 2
    flange_top = -height / 2 + 4
    notch = 4
    neck = 6.2
    shoulder = -2.5
    shaft_z = height / 2 - shaft_d / 2
    outline = [
        (-half, -height / 2),
        (-notch, -height / 2),
        (-notch, flange_top),
        (notch, flange_top),
        (notch, -height / 2),
        (half, -height / 2),
        (half, flange_top),
        (neck, flange_top),
        (neck, shoulder),
        (shaft_d / 4, shaft_z - shaft_d / 2),
        (-shaft_d / 4, shaft_z - shaft_d / 2),
        (-neck, shoulder),
        (-neck, flange_top),
        (-half, flange_top),
    ]
    rail = s3d.at(s3d.extrude(name, s3d.poly(outline), length), rx=90, y=length / 2)
    shaft = s3d.at(s3d.cylinder(name + "_shaft", shaft_d, length), x=0, z=shaft_z, rx=90, y=length / 2)
    s3d.join(rail, shaft)
    s3d.hole(rail, 4, on=s3d.grid(2, 4, width - 12, length / 3).move(y=-length / 2))
    return rail
