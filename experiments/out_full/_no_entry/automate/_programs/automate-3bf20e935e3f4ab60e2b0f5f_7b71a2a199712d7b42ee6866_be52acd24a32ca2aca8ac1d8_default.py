import sand3d as s3d
import math


def linear_drive():
    housing = housing_body()
    carriage = sliding_spinning_carriage(housing, "carriage", x=1.7, y=-0.01, z=54.17, rx=180, rz=-180)
    return s3d.assembly("linear_drive", housing, carriage)


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    carriage = s3d.at(carriage_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-254, 0))
    s3d.joint(f"{name}_spin", carriage, frame_2, kind="continuous")
    return carriage


def housing_body():
    drive_housing_piece = drive_housing("drive_housing")
    drive_housing_piece = s3d.transform(drive_housing_piece, x=0, y=330.19, z=228.56, rx=0, ry=0, rz=0)
    actuator_rod_2 = actuator_rod("actuator_rod_2")
    actuator_rod_2 = s3d.transform(actuator_rod_2, x=0, y=222.24, z=50.76, rx=0, ry=90, rz=180)
    return s3d.group("housing", drive_housing_piece, actuator_rod_2)


def carriage_body(name):
    carriage_piece = actuator_rod(f"{name}_piece")
    carriage_piece = s3d.transform(carriage_piece, x=3.4, y=-222.25, z=1.7, rx=0, ry=0, rz=0)
    return s3d.group(name, carriage_piece)


def drive_housing(name):
    return s3d.extrude(name, s3d.rect(381.0, 304.8), 254.0, both=True)


def actuator_rod(name, width=101.6, length=520.7, height=76.2):
    eye_d = height
    eye_t = height / 3
    bore_d = height / 3
    body_end = length / 2 - 63.5
    body_len = length / 2 + body_end
    body = s3d.extrude("body", s3d.rect(width, body_len), height, both=True)
    body = s3d.at(body, y=-(length / 2 - body_end) / 2)
    eye = s3d.cylinder("eye", eye_d, eye_t)
    eye = s3d.at(eye, x=-3.4, y=length / 2 - 38.1, z=11 - eye_t / 2)
    part = s3d.join(body, eye)
    s3d.hole(part, bore_d, on=(-3.4, length / 2 - 38.1))
    return part
