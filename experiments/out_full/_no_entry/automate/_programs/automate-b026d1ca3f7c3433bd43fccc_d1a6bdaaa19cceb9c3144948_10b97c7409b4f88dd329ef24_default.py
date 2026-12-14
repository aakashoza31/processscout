import math
import sand3d as s3d


def handheld_controller():
    chassis = chassis_body()
    left_crank_arm = arm(chassis, "left_crank_arm", x=-8.75, y=-4.97, z=41.4, rx=-90, ry=27.78, rz=90)
    right_crank_arm = spinning_arm(chassis, "right_crank_arm", x=8.75, y=-4.97, z=41.4, rx=90, ry=-19.05, rz=90)
    dial_carrier = carrier(chassis, "dial_carrier", x=9, y=9.03, z=41.9, ry=-90)
    return s3d.assembly("handheld_controller", chassis, left_crank_arm, right_crank_arm, dial_carrier)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_crank_arm = s3d.at(left_crank_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_crank_arm, frame, kind="continuous")
    return left_crank_arm


def spinning_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_crank_arm = s3d.at(right_crank_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", right_crank_arm, frame, kind="continuous")
    return right_crank_arm


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    dial_carrier = s3d.at(dial_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", dial_carrier, frame, kind="continuous")
    return dial_carrier


def chassis_body():
    housing = s3d.transform(controller_housing("chassis_controller_housing"), x=0, y=13.03, z=45.9)
    grip = s3d.transform(joystick_grip("chassis_joystick_grip"), x=0, y=-34.97, z=46.9)
    return s3d.group("chassis", housing, grip)


def left_crank_arm_body(name):
    piece = s3d.transform(left_crank(f"{name}_piece"), x=-8.1, y=10.59, z=0.5, ry=90, rz=-90)
    return s3d.group(name, piece)


def right_crank_arm_body(name):
    piece = s3d.transform(right_crank(f"{name}_piece"), x=-8.1, y=-10.59, z=0.5, ry=-90, rz=-90)
    return s3d.group(name, piece)


def dial_carrier_body(name):
    piece = s3d.transform(selector_dial(f"{name}_piece"), x=0, y=0, z=9, ry=90, rz=-80.27)
    return s3d.group(name, piece)


def controller_housing(name, x=20, y=80, z=40, wall=2.5, corner=10):
    housing = s3d.extrude(name, s3d.rect(z, y, r=corner), x, both=True)
    housing = s3d.shell(housing, wall)
    return s3d.at(housing, ry=90)


def left_crank(name, thickness=8, width=31.81, height=49.81, plate_t=3, corner_d=10):
    r = corner_d / 2
    y0 = -width / 2 + r
    z0 = -height / 2 + r
    top = z0 + 30
    stem = y0 + r
    right = y0 + 17
    outline = s3d.poly(
        [
            (y0, z0 - r),
            (right - r, z0 - r),
            s3d.arc(center=(right - r, z0), r=r, start=270, end=360),
            (right, top - r),
            (right + 1, top - r),
            s3d.arc(center=(right + 1, top), r=r, start=270, end=450),
            (stem + r, top + r),
            s3d.arc(center=(stem + r, top), r=r, start=90, end=180),
            (stem, z0 + 15),
            s3d.arc(center=(y0, z0 + 15), r=r, start=0, end=-90),
            s3d.arc(center=(y0, z0 + r), r=r, start=90, end=180),
            (y0 - r, z0),
            s3d.arc(center=(y0, z0), r=r, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), rx=90, rz=90, x=-thickness / 2)
    pin = crank_pin(plate_t, corner_d / 5, right + 2, top + 0.5, -thickness / 2 + plate_t)
    paddle = crank_paddle(plate_t, right, top, thickness / 2 - 2)
    return s3d.join(plate, pin, paddle)


def crank_pin(length, diameter, y, z, x):
    return s3d.at(s3d.extrude("pin", s3d.circle(diameter), length), ry=90, x=x, y=y, z=z)


def crank_paddle(t, y, z, x):
    outline = s3d.spline(
        [(y, z), (y + 1, z + 7), (y + 4, z + 14), (y + 6, z + 15), (y + 9, z + 11), (y + 9, z + 6), (y + 6, z + 1)],
        closed=True,
    )
    return s3d.at(s3d.extrude("paddle", outline, t - 1), rx=90, rz=90, x=x)


def right_crank(name, w=8, d=31.81, h=49.81, plate=3, radius=5, pin_d=2):
    z0 = -h / 2
    yl = -d / 2
    a = yl + radius
    b = a + radius
    c = b + 2 * radius + 2
    top = z0 + 8 * radius
    profile = s3d.poly(
        [
            (a, z0),
            (c - radius, z0),
            s3d.arc(center=(c - radius, z0 + radius), r=radius, start=270, end=360),
            (c, top - 2 * radius),
            (c + 1, top - 2 * radius),
            s3d.arc(center=(c + 1, top - radius), r=radius, start=270, end=450),
            (b + radius, top),
            s3d.arc(center=(b + radius, top - radius), r=radius, start=90, end=180),
            (b, z0 + 4 * radius),
            s3d.arc(center=(a, z0 + 4 * radius), r=radius, start=0, end=-90),
            s3d.arc(center=(a, z0 + 2 * radius), r=radius, start=90, end=180),
            (yl, z0 + radius),
            s3d.arc(center=(a, z0 + radius), r=radius, start=180, end=270),
        ]
    )
    frame = s3d.Frame((w / 2 - plate, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    crank = s3d.extrude(name, profile, plate, on=frame)
    leaf = crank_leaf("leaf", w, plate, c, top, radius)
    pin = s3d.at(
        s3d.cylinder("pin", pin_d, w - plate - 2), x=-w / 2 + 2, y=c + pin_d, z=top - radius + pin_d / 4, ry=90
    )
    return s3d.join(crank, leaf, pin)


def crank_leaf(name, w, t, y, z, r):
    outline = s3d.spline(
        [
            (y, z - r),
            (y - r / 4, z - r / 2),
            (y + r / 4, z + r),
            (y + r, z + 2 * r),
            (y + 1.5 * r, z + 1.8 * r),
            (y + 1.8 * r, z + r / 2),
            (y + 1.5 * r, z - r / 2),
            (y + r / 2, z - r),
        ],
        closed=True,
    )
    return s3d.extrude(name, outline, t - 1, on=s3d.Frame((-w / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))


def joystick_grip(
    name,
    grip_d=24,
    shaft_d=3,
    shaft_l=11.59,
    ball_y=-5.5,
    axis_z=-1,
    shaft_y=12.2,
    ear_h=8,
    ear_d=5,
    ear_angle=30,
    ear_forward=1.5,
):
    ball = s3d.at(s3d.sphere(name, grip_d), y=ball_y, z=-grip_d / 2 + axis_z)
    shaft = rounded_shaft(name + "_shaft", shaft_d, shaft_l, shaft_y, axis_z)
    ear = pointed_ear(name + "_ear", grip_d, ear_h, ear_d, ear_angle, ball_y + ear_forward, axis_z)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(ball, shaft, ear, twin)


def rounded_shaft(name, diameter, length, y, z):
    shaft = s3d.cylinder(name, diameter, length)
    shaft = s3d.fillet(shaft, diameter / 3, edges="top")
    return s3d.at(shaft, y=y - length / 2, z=z, rx=-90)


def pointed_ear(name, grip_d, height, diameter, angle, y, z):
    ear = s3d.cone(name, diameter, height)
    return s3d.at(
        ear,
        x=grip_d / 2 - height * math.sin(math.radians(angle)),
        y=y,
        z=z + grip_d / 2 + 2 - height * math.cos(math.radians(angle)),
        ry=angle,
    )


def selector_dial(name, length=18, width=17.53, height=20.09, shaft_d=2, wheel_t=3):
    spindle = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), ry=90)
    cam = cam_lobe("cam", width, height, wheel_t)
    cam = s3d.transform(cam, x=length / 2 - shaft_d - wheel_t / 2)
    twin = s3d.transform(s3d.copy(cam), mirror="x")
    twin = s3d.transform(twin, rx=180)
    return s3d.join(spindle, cam, twin)


def cam_lobe(name, width, height, thickness):
    outline = s3d.spline(
        [
            (-height * 0.486, width * 0.209),
            (-height * 0.431, width * 0.391),
            (-height * 0.202, width * 0.485),
            (height * 0.050, width * 0.375),
            (height * 0.183, width * 0.237),
            (height * 0.243, 0),
            (height * 0.185, -width * 0.176),
            (-height * 0.009, -width * 0.248),
            (-height * 0.238, -width * 0.196),
            (-height * 0.402, -width * 0.052),
        ],
        closed=True,
    )
    return s3d.at(s3d.extrude(name, outline, thickness, both=True), ry=90)
