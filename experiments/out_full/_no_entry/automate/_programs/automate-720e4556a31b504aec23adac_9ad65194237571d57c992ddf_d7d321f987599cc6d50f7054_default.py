import sand3d as s3d
import math


def rotary_cutter():
    part_a = part_a_body()
    part_c_body = cutter_wheel(part_a, "part_c_body", x=32.2, y=5, z=50, rx=90)
    part_b_body = wheel_axle(part_c_body, "part_b_body", x=-48.11, y=25.61, rx=-180, rz=176.07)
    return s3d.assembly("rotary_cutter", part_a, part_c_body, part_b_body)


def cutter_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body = s3d.at(part_c_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", wheel_body, frame, kind="continuous")
    return wheel_body


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle_body = s3d.at(part_b_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", axle_body, frame, kind="continuous")
    return axle_body


def part_a_body():
    handle_piece = s3d.transform(cutter_handle("part_a_body_piece"), x=16.27, y=-2.5, z=73.63, ry=56.02)
    return s3d.group("part_a_body", handle_piece)


def part_c_body(name):
    wheel_piece = s3d.transform(cutting_wheel(f"{name}_piece"), x=-35, y=0, z=2.5, rx=-90)
    return s3d.group(name, wheel_piece)


def part_b_body(name):
    pin_piece = s3d.transform(axle_pin(f"{name}_piece"), x=0, y=0, z=-5, rx=90)
    return s3d.group(name, pin_piece)


def cutter_handle(name, w=87, t=5, h=65.75):
    halfw = w / 2
    halfh = h / 2
    nose = 28.5
    plate = s3d.extrude(
        name,
        s3d.poly(
            [
                (-halfw, -4),
                (-halfw, 4),
                (-42, 15),
                (-38, 27),
                (-34, halfh),
                (-25, 32),
                (-15, 28),
                (0, 23),
                (18, 18),
                (nose, 15),
                (38, 10),
                (43.5, 4),
                (43.5, -4),
                (38, -10),
                (nose, -15),
                (18, -18),
                (0, -23),
                (-15, -28),
                (-25, -32),
                (-34, -halfh),
                (-38, -27),
                (-42, -15),
            ],
            fillet=4,
        ),
        t,
        both=True,
    )
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, 10, on=s3d.local(plate, nose, 0, 0))
    slot = s3d.extrude(
        "slot",
        s3d.poly(
            [
                (-20, -25),
                (-16, -24),
                (-19, -16),
                (-22, -8),
                (-24, 0),
                (-22, 8),
                (-19, 16),
                (-16, 24),
                (-20, 25),
                (-24, 17),
                (-27, 8),
                (-29, 0),
                (-27, -8),
                (-24, -17),
            ],
            fillet=1.5,
        ),
        t + 2,
        both=True,
    )
    slot = s3d.at(slot, rx=90)
    s3d.cut(plate, slot)
    return plate


def axle_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 10.0, both=True), rx=90)


def cutting_wheel(name, w=130, thickness=5, h=100, small_d=5, large_d=10):
    wheel = s3d.extrude(name, s3d.ellipse(w, h), thickness, both=True)
    s3d.hole(wheel, small_d, on=(-13.11, 25.61))
    s3d.hole(wheel, large_d, on=(35, 0))
    return s3d.at(wheel, rx=90)
