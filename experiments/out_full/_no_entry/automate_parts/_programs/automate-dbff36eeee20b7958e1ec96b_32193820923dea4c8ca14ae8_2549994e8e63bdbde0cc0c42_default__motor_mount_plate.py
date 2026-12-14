import math

import sand3d as s3d


def motor_mount_plate_alone():
    b0 = motor_mount_plate_body()
    return s3d.assembly("motor_mount_plate_alone", b0)


def motor_mount_plate_body():
    return s3d.group(
        "motor_mount_plate_body",
        s3d.transform(motor_mount_plate("motor_mount_plate"), x=0, y=0, z=20.75, rx=0, ry=0, rz=0),
    )


def motor_mount_plate(
    name,
    width=63.23,
    thickness=8,
    height=41.5,
    plate_t=3,
    corner_r=5,
    shoulder_x=13.54,
    nose_z=2.68,
    motor_x=-10.86,
    motor_d=23.5,
    screw_pitch=31.5,
    screw_d=3.5,
    nose_x=24.35,
    nose_d=5.5,
    pad_left=1.44,
    pad_right=16.35,
    pad_height=6.5,
):
    a = width / 2 - corner_r
    b = height / 2 - corner_r
    outline = s3d.poly(
        [
            (-a, -height / 2),
            (shoulder_x, -height / 2),
            s3d.arc(center=(shoulder_x, -b), r=corner_r, start=270, end=315),
            (a + corner_r / math.sqrt(2), -nose_z - corner_r / math.sqrt(2)),
            s3d.arc(center=(a, -nose_z), r=corner_r, start=315, end=360),
            (width / 2, nose_z),
            s3d.arc(center=(a, nose_z), r=corner_r, start=0, end=45),
            (shoulder_x + corner_r / math.sqrt(2), b + corner_r / math.sqrt(2)),
            s3d.arc(center=(shoulder_x, b), r=corner_r, start=45, end=90),
            (-a, height / 2),
            s3d.arc(center=(-a, b), r=corner_r, start=90, end=180),
            (-width / 2, -b),
            s3d.arc(center=(-a, -b), r=corner_r, start=180, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, plate_t, both=True)
    plate = drill_mount(plate, motor_x, motor_d, screw_pitch, screw_d, nose_x, nose_d)
    plate = s3d.at(plate, rx=90, y=(thickness - plate_t) / 2)
    pad = s3d.extrude(
        "rear_pad", s3d.rect(pad_right - pad_left, thickness - plate_t), pad_height, both=True
    )
    pad = s3d.at(pad, x=(pad_left + pad_right) / 2, y=-plate_t / 2)
    return s3d.join(plate, pad)


def drill_mount(plate, motor_x, motor_d, pitch, screw_d, nose_x, nose_d):
    plate = s3d.hole(plate, motor_d, on=(motor_x, 0))
    plate = s3d.hole(plate, nose_d, on=(nose_x, 0))
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((motor_x, 0, 0)))
    return s3d.hole(plate, screw_d, on=frames)
