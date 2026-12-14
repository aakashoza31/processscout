import math
import sand3d as s3d


def parallel_clamp():
    fixed_jaw = fixed_jaw_body()
    rail_carriage = guide_carriage(fixed_jaw, "rail_carriage", x=211.33, y=6.35, z=50.82, ry=90)
    screw_carriage = screw_drive(fixed_jaw, "screw_carriage", x=245.37, y=-133.35, z=63.52, ry=90)
    swivel_jaw = pivot_jaw(screw_carriage, "swivel_jaw", z=-524.81, rz=90)
    moving_jaw = clamp_jaw(screw_carriage, "moving_jaw", z=-321.99, rx=180, rz=90)
    return s3d.assembly("parallel_clamp", fixed_jaw, rail_carriage, screw_carriage, swivel_jaw, moving_jaw)


def guide_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail_carriage = s3d.at(rail_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", rail_carriage, frame, kind="prismatic", range=(0, 68))
    return rail_carriage


def screw_drive(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    screw_carriage = s3d.at(screw_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", screw_carriage, frame, kind="prismatic", range=(-55.9, 55.9))
    return screw_carriage


def pivot_jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swivel_jaw = s3d.at(swivel_jaw_body(name), on=frame)
    s3d.joint(f"{name}_spin", swivel_jaw, frame, kind="continuous")
    return swivel_jaw


def clamp_jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_jaw = s3d.at(moving_jaw_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_jaw, frame, kind="prismatic", range=(-356, 190.1))
    return moving_jaw


def fixed_jaw_body():
    bracket = s3d.transform(fixed_jaw_bracket("fixed_jaw_bracket"), x=251.72, y=-63.5, z=50.82)
    jaw = s3d.transform(jaw_plate("jaw_plate_2"), x=276.98, y=-146.05, z=63.52)
    grip = s3d.transform(handle_grip("handle_grip"), x=169.17, y=6.35, z=50.82)
    return s3d.group("fixed_jaw", bracket, jaw, grip)


def rail_carriage_body(name):
    guide = s3d.transform(guide_rod(f"{name}_guide_rod"), z=-76.2, ry=90)
    rail = s3d.transform(clamp_rail(f"{name}_clamp_rail"), y=12.7, z=-146.05, ry=-90)
    return s3d.group(name, guide, rail)


def screw_carriage_body(name):
    piece = s3d.transform(lead_screw(f"{name}_piece"), z=-245.41, rx=90)
    return s3d.group(name, piece)


def swivel_jaw_body(name):
    piece = s3d.transform(jaw_plate(f"{name}_piece"), x=-12.7, z=2.38, ry=90, rz=-90)
    return s3d.group(name, piece)


def moving_jaw_body(name):
    piece = s3d.transform(clamp_rail(f"{name}_piece"), x=152.4, y=12.7, z=6.35, ry=90, rz=-90)
    return s3d.group(name, piece)


def fixed_jaw_bracket(name, w=12.7, length=165.1, height=50.8):
    rail_h = height / 2
    lug_len = height / 2
    bore_small = w / 2
    bore_large = w
    lug_pitch = (length - lug_len) / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, length), rail_h), z=-height / 2)
    lug = s3d.at(s3d.extrude("lug", s3d.rect(w, lug_len), rail_h), z=0)
    left = s3d.at(s3d.copy(lug), y=-lug_pitch)
    right = s3d.at(lug, y=lug_pitch)
    s3d.join(body, left, right)
    s3d.hole(body, bore_small, on=s3d.local(body, 0, 69.85, 0, ry=90))
    s3d.hole(body, bore_large, on=s3d.local(body, 0, -69.85, 12.7, ry=90))
    return body


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 152.4, both=True), ry=90)


def jaw_plate(name, thickness=4.76, width=76.2, height=88.9, bore_d=12.7, bore_y=12.7):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, 0, bore_y, 0, ry=90))
    return plate


def clamp_rail(name, width=12.7, length=330.2, height=101.6):
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    s3d.hole(rail, width / 2, on=s3d.Frame((0, -12.7, 0), normal=(1, 0, 0)))
    s3d.hole(rail, width, on=s3d.Frame((0, -152.4, 12.7), normal=(1, 0, 0)))
    return rail


def handle_grip(name):
    ob = s3d.extrude(name, s3d.circle(19.05), 152.4, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob, ry=90)


def lead_screw(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 558.8, both=True), rx=90)
