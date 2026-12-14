import math

import sand3d as s3d


def hooked_frame_half_alone():
    b0 = hooked_frame_half_body()
    return s3d.assembly("hooked_frame_half_alone", b0)


def hooked_frame_half_body():
    return s3d.group(
        "hooked_frame_half_body",
        s3d.transform(hooked_frame_half("hooked_frame_half"), x=0, y=0, z=5.46, rx=0, ry=0, rz=0),
    )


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
        [
            (-arm_x, end_y, rail_z),
            (-arm_x, rail_y, rail_z),
            (arm_x, rail_y, rail_z),
            (arm_x, end_y, rail_z),
        ],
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
    paddle = s3d.extrude(
        "paddle", outline, t, on=s3d.Frame((x - t / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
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
    return s3d.extrude(
        "hook", outline, width, on=s3d.Frame((-width / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
