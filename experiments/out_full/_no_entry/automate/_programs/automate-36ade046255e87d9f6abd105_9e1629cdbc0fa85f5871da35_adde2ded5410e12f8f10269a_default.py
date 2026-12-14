import sand3d as s3d
import math


def back_half_assembly():
    back_half = back_half_body()
    front_half_hook_body = spinning_body(
        back_half, "front_half_hook_body", x=23.35, y=0.57, z=14.05, rx=90, ry=-17.71, rz=90
    )
    return s3d.assembly("back_half_assembly", back_half, front_half_hook_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(front_half_hook_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def back_half_body():
    rear_frame_half = s3d.at(rear_frame_half_part("back_half_piece"), x=-0.02, y=9.62, z=12.08, rx=-12.29)
    return s3d.group("back_half_body", rear_frame_half)


def front_half_hook_body(name):
    piece = s3d.transform(hooked_frame_half(f"{name}_piece"), x=-9.98, y=-1.78, z=-23.37, ry=-90, rz=-90)
    return s3d.group(name, piece)


def rear_frame_half_part(
    name, w=46.93, d=25.87, t=7.35, rod_d=2.54, ear_d=6.6, ear_t=1.9, rod_x=20.83, ear_y=-9.26, top_y=11.57, blend_l=6.4
):
    ear_x = w / 2 - ear_t / 2
    end_y = ear_y + blend_l
    frame = s3d.wire(name, [(-rod_x, end_y, 0), (-rod_x, top_y, 0), (rod_x, top_y, 0), (rod_x, end_y, 0)], rod_d)
    ear = eye_transition("eye", ear_d, ear_t, rod_d, ear_x, rod_x, ear_y, blend_l)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(frame, ear, twin)


def eye_transition(name, diameter, thickness, bore, eye_x, rod_x, eye_y, length):
    ear = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    ear = s3d.at(ear, ry=90, x=eye_x, y=eye_y)
    transition = s3d.loft(
        "transition", s3d.station(0, thickness, diameter, x=eye_x), s3d.station(length, bore, bore, x=rod_x)
    )
    transition = s3d.at(transition, rx=-90, y=eye_y)
    ear = s3d.join(ear, transition)
    return s3d.hole(ear, bore, on=s3d.Frame((eye_x + thickness / 2, eye_y, 0), normal=(1, 0, 0)))


def hooked_frame_half(
    name,
    w=46.93,
    d=27.29,
    t=10.91,
    rod_d=2.54,
    arm_x=20.83,
    rail_y=-10.85,
    end_y=9.98,
    rail_z=1.78,
    paddle_d=6.6,
    paddle_pitch=41.05,
    plate_t=1.905,
    hook_w=3.56,
):
    frame = s3d.wire(
        name,
        [(-arm_x, end_y, rail_z), (-arm_x, rail_y, rail_z), (arm_x, rail_y, rail_z), (arm_x, end_y, rail_z)],
        rod_d,
    )
    end = end_paddle(paddle_pitch / 2, end_y, rail_z, paddle_d, plate_t, rod_d, w)
    s3d.join(frame, end, s3d.transform(s3d.copy(end), mirror="x"))
    hook = centre_hook(hook_w, rail_y, rail_z, plate_t)
    return s3d.join(frame, hook)


def end_paddle(x, y, z, d, t, pin_d, w):
    r = d / 2
    outline = s3d.poly(
        [
            (y - d, z - pin_d / 2),
            (y - r / 2, z - r * 0.866),
            s3d.arc(center=(y, z), r=r, start=240, end=480),
            (y - d, z + pin_d / 2),
        ]
    )
    paddle = s3d.extrude("paddle", outline, t, on=s3d.Frame((x - t / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
    pin = s3d.at(s3d.cylinder("pin", pin_d, w / 2 - x - t / 2), x=x + t / 2, y=y, z=z, ry=90)
    return s3d.join(paddle, pin)


def centre_hook(width, rail_y, rail_z, wall):
    cy = -11.49
    cz = -3.3
    r = wall
    inner = r / 2
    outline = s3d.poly(
        [
            (cy + r, rail_z),
            (cy + r, cz),
            s3d.arc(center=(cy, cz), r=r, start=0, end=-180),
            (cy - r, -1.39),
            (-13.26, -0.3),
            (-13.15, 0.42),
            s3d.arc(center=(-12.78, 0.42), r=0.475, start=150, end=0),
            (-12.44, -1.39),
            (cy - inner, cz),
            s3d.arc(center=(cy, cz), r=inner, start=180, end=360),
            (cy + inner, -1.39),
            (-12.0, 0.9),
        ]
    )
    return s3d.extrude("hook", outline, width, on=s3d.Frame((-width / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
