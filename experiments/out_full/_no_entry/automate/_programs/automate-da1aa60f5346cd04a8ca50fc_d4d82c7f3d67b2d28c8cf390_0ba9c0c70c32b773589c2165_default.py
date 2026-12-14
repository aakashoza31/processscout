import sand3d as s3d
import math


def gear_mechanism():
    wheel_carrier = wheel_carrier_body()
    pinion_rotor = pinion(wheel_carrier, "pinion_rotor", x=-1.83, y=-16.14, z=5, rz=-120.04)
    return s3d.assembly("gear_mechanism", wheel_carrier, pinion_rotor)


def pinion(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pinion_rotor = s3d.at(pinion_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pinion_rotor, frame, kind="continuous")
    return pinion_rotor


def wheel_carrier_body():
    drive_key_1 = s3d.transform(drive_key("drive_key_1"), x=10, y=13.8, z=10.5)
    drive_key_2 = s3d.transform(drive_key("drive_key_2"), x=0, y=13.8, z=10.5)
    drive_wheel_piece = s3d.transform(drive_wheel("drive_wheel"), x=0, y=13.8, z=5)
    drive_key_3 = s3d.transform(drive_key("drive_key_3"), x=-5, y=13.8, z=10.5)
    shaft_bearing_piece = s3d.transform(shaft_bearing("shaft_bearing"), x=-1.83, y=-16.14, z=5, rz=-43.16)
    drive_key_4 = s3d.transform(drive_key("drive_key_4"), x=5, y=13.8, z=10.5)
    drive_key_5 = s3d.transform(drive_key("drive_key_5"), x=-10, y=13.8, z=10.5)
    return s3d.group(
        "wheel_carrier",
        drive_key_1,
        drive_key_2,
        drive_wheel_piece,
        drive_key_3,
        shaft_bearing_piece,
        drive_key_4,
        drive_key_5,
    )


def pinion_rotor_body(name):
    pinion_gear_piece = s3d.transform(pinion_gear(f"{name}_pinion_gear"), z=22.5)
    pinion_shaft_piece = s3d.transform(pinion_shaft(f"{name}_pinion_shaft"), z=10)
    return s3d.group(name, pinion_gear_piece, pinion_shaft_piece)


def drive_key(name):
    return s3d.extrude(name, s3d.rect(3.0, 3.0), 3.0, both=True)


def drive_wheel(name, diameter=40, thickness=10, recess_width=2, recess_depth=1, count=6, pitch=5):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    cut_recesses(wheel, recess_width, recess_depth, count, pitch)
    return wheel


def cut_recesses(wheel, width, depth, count, pitch):
    s3d.pocket(wheel, s3d.rect(width, width), depth, on=s3d.grid(count, 1, pitch).move(z=5))


def pinion_gear(name, d=26, root_d=20, h=5, teeth=10, tip_width=3, root_width=4):
    root = s3d.extrude(name, s3d.circle(root_d), h, both=True)
    return add_teeth(root, d, root_d, h, teeth, tip_width, root_width)


def add_teeth(root, d, root_d, h, count, tip_width, root_width):
    profile = s3d.poly(
        [
            (root_d / 2 - tip_width / 2, -root_width / 2),
            (d / 2, -tip_width / 2),
            (d / 2, tip_width / 2),
            (root_d / 2 - tip_width / 2, root_width / 2),
        ]
    )
    tooth = s3d.extrude("tooth", profile, h, both=True)
    return s3d.join(root, s3d.at(tooth, on=s3d.ring(count, 0, start=90)))


def shaft_bearing(name, d=20, h=10, bore_d=5, bore_depth=5):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d, depth=bore_depth, on=s3d.local(body, z=h / 2))
    return body


def pinion_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 20.0, both=True))
