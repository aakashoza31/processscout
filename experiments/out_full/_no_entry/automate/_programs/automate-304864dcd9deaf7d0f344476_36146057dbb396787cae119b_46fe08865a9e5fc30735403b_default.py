import math
import sand3d as s3d


def sliding_fixture():
    frame_ = frame_body()
    sleeve_carriage = carriage(frame_, "sleeve_carriage", x=-4.99, y=-154.98, z=59.96, ry=-90)
    plate_carriage = sliding_carriage(frame_, "plate_carriage", x=-0.99, y=155.02, z=59.96, ry=-90)
    return s3d.assembly("sliding_fixture", frame_, sleeve_carriage, plate_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(sleeve_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-10, 10))
    return carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(plate_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-11, 9))
    return carriage


def frame_body():
    support_bracket_1 = s3d.transform(support_bracket("support_bracket_1"), x=0.01, y=95.02, z=42.46, rx=90, ry=0, rz=0)
    support_bracket_2 = s3d.transform(
        support_bracket("support_bracket_2"), x=0.01, y=-94.98, z=42.46, rx=90, ry=0, rz=0
    )
    return s3d.group("frame", support_bracket_1, support_bracket_2)


def sleeve_carriage_body(name):
    piece = s3d.transform(flanged_sleeve(f"{name}_piece"), x=30, y=60, z=-5, rx=90, ry=0, rz=90)
    return s3d.group(name, piece)


def plate_carriage_body(name):
    piece = s3d.transform(work_plate(f"{name}_piece"), x=6, y=-60, z=0, rx=90, ry=0, rz=90)
    return s3d.group(name, piece)


def support_bracket(
    name,
    width=140,
    depth=85,
    height=140,
    bore_d=94,
    shaft_d=100,
    plate_t=12,
    rail_t=20,
    spine_t=10,
    front_depth=25,
    boss_length=55,
    mouth_r=5,
):
    front_y = depth / 2
    plate_front = front_y - front_depth
    plate_back = plate_front - plate_t
    rear_y = -depth / 2
    plate = s3d.extrude(name, s3d.rect(width, height), plate_t, both=True)
    plate = s3d.at(plate, rx=90, y=(plate_front + plate_back) / 2)
    s3d.hole(plate, bore_d + 2 * mouth_r, on=s3d.Frame((0, plate_front, 0), normal=(0, 1, 0)))
    spine = s3d.extrude("spine", s3d.rect(spine_t, front_depth), height, both=True)
    spine = s3d.at(spine, x=(width - spine_t) / 2, y=(plate_front + front_y) / 2)
    top = sloped_rail("upper_rail", width, height / 2, rail_t, plate_front, front_y, 30)
    bottom = sloped_rail("lower_rail", width, height / 2, rail_t, plate_front, front_y, 27.5)
    bottom = s3d.transform(bottom, mirror="z")
    boss = bore_neck("neck", bore_d, shaft_d, rear_y, plate_back, plate_front, boss_length, spine_t, mouth_r)
    return s3d.join(plate, spine, top, bottom, boss)


def sloped_rail(name, width, top_z, thickness, back_y, front_y, slope):
    inner_z = top_z - thickness
    rise = thickness / 2
    end_y = back_y + rise / math.tan(math.radians(slope))
    profile = s3d.poly(
        [(back_y, top_z), (front_y, top_z), (front_y, inner_z), (end_y, inner_z), (back_y, inner_z + rise)]
    )
    return s3d.extrude(name, profile, width, on=s3d.Frame((-width / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))


def bore_neck(name, bore_d, shaft_d, rear_y, plate_back, plate_front, length, taper_length, radius):
    inner = bore_d / 2
    outer = shaft_d / 2
    mouth = inner + radius
    cone_r = outer - taper_length * math.tan(math.radians(10))
    profile = s3d.poly(
        [
            (inner, rear_y),
            (cone_r, rear_y),
            (outer, rear_y + taper_length),
            (outer, plate_back),
            (mouth, plate_back),
            (mouth, plate_front),
            s3d.arc(center=(mouth, rear_y + length), r=radius, start=90, end=180),
            (inner, rear_y),
        ]
    )
    neck = s3d.revolve(name, profile)
    return s3d.at(neck, rx=-90)


def flanged_sleeve(name, width=120, height=60, bore_d=94, shaft_d=100):
    flange_t = height / 5
    sleeve_h = height - flange_t
    flange = s3d.extrude("flange", s3d.rect(width, width), flange_t, taper=10)
    sleeve = s3d.at(s3d.cylinder("sleeve", shaft_d, sleeve_h), z=flange_t)
    part = s3d.join(flange, sleeve)
    s3d.hole(part, bore_d)
    return s3d.transform(part, z=-height / 2)


def work_plate(name, w=120, d=120, t=12):
    inset = t / math.sqrt(3)
    section = s3d.poly([(-w / 2, -t / 2), (w / 2, -t / 2), (w / 2 - inset, t / 2), (-w / 2 + inset, t / 2)])
    plate = s3d.at(s3d.extrude(name, section, d, both=True), rx=90)
    return plate
