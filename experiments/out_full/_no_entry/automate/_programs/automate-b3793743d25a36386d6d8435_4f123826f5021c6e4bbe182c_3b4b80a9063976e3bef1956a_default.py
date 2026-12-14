import math
import sand3d as s3d


def hand_cranked_drum():
    bearing_housing = bearing_housing_body()
    sliding_shaft = shaft(bearing_housing, "sliding_shaft", x=-73.65, y=-7.45, z=98.19, rx=90)
    crank_arm = arm(sliding_shaft, "crank_arm", rx=-180, rz=90)
    drum_rotor = rotor(crank_arm, "drum_rotor", x=-23.58, y=97.41, z=5, rz=-160.62)
    return s3d.assembly("hand_cranked_drum", bearing_housing, sliding_shaft, crank_arm, drum_rotor)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(-20, 20))
    return sliding_shaft


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_arm = s3d.at(crank_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_arm, frame, kind="continuous")
    return crank_arm


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drum_rotor = s3d.at(drum_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", drum_rotor, frame, kind="continuous")
    return drum_rotor


def bearing_housing_body():
    bearing_block_piece = bearing_block("bearing_housing_piece")
    return s3d.group("bearing_housing", s3d.transform(bearing_block_piece, x=-73.65, y=-197.45, z=98.19))


def sliding_shaft_body(name):
    piece = drive_shaft(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=0, y=0, z=100, ry=90))


def crank_arm_body(name):
    piece = crank_link(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=-11.79, y=48.71, z=2.5, ry=-90, rz=-70.62))


def drum_rotor_body(name):
    rod_1 = s3d.transform(rod(f"{name}_drum_rod_1", 10, 200), x=-23.63, y=-39.58, z=100, ry=90, rz=18.57)
    rod_2 = s3d.transform(rod(f"{name}_drum_rod_2", 10, 200), x=42.73, y=-17.29, z=100, ry=90, rz=18.57)
    rod_3 = s3d.transform(rod(f"{name}_drum_rod_3", 10, 200), x=20.7, y=-61.62, z=100, ry=90, rz=18.57)
    plate_1 = s3d.transform(drum_end_plate(f"{name}_drum_end_plate_1"), x=9.55, y=-28.44, z=205, rx=90, rz=18.57)
    rod_4 = s3d.transform(rod(f"{name}_drum_rod_4", 10, 200), x=-1.59, y=4.74, z=100, ry=90, rz=18.57)
    plate_2 = s3d.transform(drum_end_plate(f"{name}_drum_end_plate_2"), x=9.55, y=-28.44, z=5, rx=90, rz=18.57)
    return s3d.group(name, rod_1, rod_2, rod_3, plate_1, rod_4, plate_2)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def bearing_block(name, w=60, depth=20, h=60, bore_d=30):
    block = s3d.extrude(name, s3d.rect(w, depth), h, both=True)
    bore_frame = s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(block, bore_d, on=bore_frame)
    return block


def crank_link(name, thickness=5, width=15, length=114.72, offset=10.08):
    center_distance = length - width
    angle = math.degrees(math.atan(offset / center_distance))
    link = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    link = s3d.at(link, ry=90)
    link = s3d.transform(link, rx=-angle)
    return link


def drum_end_plate(name):
    return s3d.at(s3d.extrude(name, s3d.circle(80.0), 10.0, both=True), rx=90)


def drive_shaft(name):
    return rod(name, 30, 200)
