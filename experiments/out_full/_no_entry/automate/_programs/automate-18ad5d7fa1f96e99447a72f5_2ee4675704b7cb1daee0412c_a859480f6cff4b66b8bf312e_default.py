import math
import sand3d as s3d


def toy_car():
    part_b = part_b_body()
    front = wheel_axle(part_b, "front", x=39.5, y=55.11, z=10.13, ry=90)
    rear = wheel_axle(part_b, "rear", x=39.5, y=-49.99, z=10.01, ry=90)
    return s3d.assembly("toy_car", part_b, front, rear)


def wheel_axle(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(axle_body(f"{stem}_axle"), on=frame)
    s3d.joint(f"{stem}_axle_spin", axle, frame, kind="continuous")
    left_frame = s3d.local(axle, 0, 0, 0, 0, 0, 0)
    left_wheel = s3d.at(wheel_body(f"{stem}_left_wheel"), on=left_frame)
    s3d.joint(f"{stem}_left_wheel_spin", left_wheel, left_frame, kind="continuous")
    right_frame = s3d.local(axle, 0, 0, -79, -180, 0, 0)
    right_wheel = s3d.at(wheel_body(f"{stem}_right_wheel"), on=right_frame)
    s3d.joint(f"{stem}_right_wheel_spin", right_wheel, right_frame, kind="continuous")
    return s3d.assembly(stem, axle, left_wheel, right_wheel, axle=axle, left_wheel=left_wheel, right_wheel=right_wheel)


def part_b_body():
    piece = s3d.transform(part_b("part_b_piece"), z=15.1)
    return s3d.group("part_b_body", piece)


def axle_body(name):
    piece = s3d.transform(axle(f"{name}_piece"), x=0, y=0, z=-39.5, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def wheel_body(name):
    piece = s3d.transform(wheel(f"{name}_piece"), x=0, y=0, z=-7.5, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def wheel(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 15.0, both=True)
    s3d.hole(ob, 4.0)
    return s3d.at(ob, ry=90)


def part_b(name, w=45, length=200, h=30, notch=20, ramp_run=80, ramp_slope=0.2, bevel=10):
    end = length / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-end, -top),
            (end - bevel, -top),
            (end, -top + bevel),
            (end, top),
            (notch / 2, top),
            (notch / 2, 0),
            (-notch / 2, 0),
            (-notch / 2, top),
            (-end + ramp_run, top),
            (-end, top - ramp_run * ramp_slope),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    body = cross_bore(body, 5.02, 55.11, -4.97)
    body = cross_bore(body, 5.01, -49.99, -5.09)
    return body


def cross_bore(body, diameter, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.0), 79.0, both=True), ry=90)
