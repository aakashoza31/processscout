import math
import sand3d as s3d


def motorized_tilting_platform():
    motor_mount = motor_mount_body()
    motor_side_fork = universal_joint_fork(motor_mount, "motor_side_fork", x=-3.85, y=9.36, z=284.25)
    joint_core = core(motor_side_fork, "joint_core", y=5.15, z=-13.46, ry=-90, rz=-90)
    platform_side_fork = universal_joint_fork(
        joint_core,
        "platform_side_fork",
        x=2.52,
        y=-4.47,
        z=-5.14,
        rx=-90,
        rz=-150.56,
        piece_rx=-90,
        piece_ry=0,
        piece_rz=-171.66,
        piece_x=7.85,
        piece_y=1.15,
        piece_z=-5.13,
    )
    rod_mount = mount(platform_side_fork, "rod_mount", x=7.47, y=1.09, z=-5.13, rx=90, ry=63.16, rz=-81.66)
    return s3d.assembly(
        "motorized_tilting_platform", motor_mount, motor_side_fork, joint_core, platform_side_fork, rod_mount
    )


def universal_joint_fork(
    parent,
    name,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    piece_x=0,
    piece_y=0,
    piece_z=-5.52,
    piece_rx=0,
    piece_ry=90,
    piece_rz=180,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(side_fork_body(name, piece_x, piece_y, piece_z, piece_rx, piece_ry, piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def core(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(joint_core_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rod_mount_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def motor_mount_body():
    motor = s3d.transform(stepper_motor("motor_mount_stepper_motor"), x=-3.85, y=9.36, z=320.25, rx=180, rz=-98.49)
    plate = s3d.transform(mounting_plate("motor_mount_mounting_plate"), x=58.95, y=-0.03, z=303.07, rz=-8.51)
    return s3d.group("motor_mount", motor, plate)


def side_fork_body(name, x=0, y=0, z=-5.52, rx=0, ry=90, rz=180):
    piece = s3d.transform(universal_joint_yoke(f"{name}_piece"), x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def joint_core_body(name):
    piece = s3d.transform(universal_joint_ball(f"{name}_piece"), z=-5.14, rx=90, rz=-150.56)
    return s3d.group(name, piece)


def rod_mount_body(name):
    piece = s3d.transform(tilt_rod(f"{name}_piece"), z=-151.3, rx=-90)
    return s3d.group(name, piece)


def universal_joint_ball(
    name, diameter=10.58, outer_diameter=12.7, shaft_diameter=2.54, shaft_length=1.08, shaft_radius=5.68
):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
    pins = radial_pins(outer_diameter, shaft_diameter, shaft_radius - shaft_length / 2)
    return s3d.join(ball, pins)


def radial_pins(envelope_d, pin_d, root):
    pin = s3d.at(s3d.cylinder("pin", pin_d, envelope_d / 2 - root), ry=90, x=root)
    pins = s3d.at(pin, on=s3d.ring(4, 0))
    joined = s3d.join(pins[0], pins[1:])
    envelope = s3d.at(s3d.sphere("envelope", envelope_d), z=-envelope_d / 2)
    joined = s3d.intersect(joined, envelope)
    return s3d.transform(joined, ry=90)


def universal_joint_yoke(
    name,
    length=22.23,
    diameter=12.7,
    bore=6.34,
    fork_bore=10.58,
    pin=2.54,
    ear_radius=3.175,
    shoulder=0.065,
    pin_x=7.94,
    root_x=3.24,
    bevel=0.635,
    cross_x=-7.3,
    cross_d=1.57,
    oil_d=2.12,
):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, ry=90)
    s3d.chamfer(body, bevel, edges="bottom")
    axial_bores(body, length, shoulder, bore, fork_bore)
    fork_envelope(body, length, diameter, ear_radius, root_x, pin_x, shoulder)
    s3d.hole(body, pin, on=s3d.Frame((pin_x, -diameter / 2, 0), (0, -1, 0)))
    s3d.hole(body, cross_d, on=s3d.Frame((cross_x, diameter / 2, 0), (0, 1, 0)), depth=diameter / 2)
    s3d.hole(body, oil_d, on=s3d.Frame((cross_x, 0, diameter / 2)), depth=1.59)
    return body


def axial_bores(body, length, shoulder, bore, fork_bore):
    s3d.hole(body, bore, on=s3d.Frame((-length / 2, 0, 0), (-1, 0, 0)))
    s3d.hole(body, fork_bore, on=s3d.Frame((length / 2, 0, 0), (1, 0, 0)), depth=length / 2 - shoulder)


def fork_envelope(body, length, diameter, radius, root_x, pin_x, shoulder):
    outline = s3d.poly(
        [
            (-length / 2, -diameter / 2),
            (-length / 2, diameter / 2),
            (shoulder, diameter / 2),
            s3d.arc(center=(root_x, diameter / 2), r=radius, start=180, end=270),
            (pin_x, radius),
            s3d.arc(center=(pin_x, 0), r=radius, start=90, end=-90),
            (root_x, -radius),
            s3d.arc(center=(root_x, -diameter / 2), r=radius, start=90, end=180),
        ]
    )
    envelope = s3d.extrude("fork envelope", outline, diameter, both=True)
    envelope = s3d.at(envelope, rx=90)
    s3d.intersect(body, envelope)


def stepper_motor(name, w=42.42, d=42.42, h=72):
    corner = w / 6
    profile = s3d.rect(w, d, chamfer=corner)
    case_h = h - 24
    case = s3d.at(s3d.extrude(name, profile, case_h, both=True), z=-12)
    s3d.hole(case, 3, depth=6, on=s3d.grid(2, 2, 31, 31).move(z=9))
    boss = s3d.at(s3d.cylinder("boss", 22, 2), z=12)
    shaft = s3d.at(s3d.cylinder("shaft", 5, 22), z=14)
    s3d.join(case, boss, shaft)
    return case


def mounting_plate(name, w=190, d=100, t=6.35, bore_d=13, second_d=13.05, pitch=63.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=(0, 0))
    s3d.hole(plate, second_d, on=(-pitch, 0))
    return plate


def tilt_rod(name, length=303.7, diameter=8):
    rod = s3d.thread(name, diameter, length, 1.5)
    return s3d.at(rod, rx=90, y=length / 2 + 0.5421)
