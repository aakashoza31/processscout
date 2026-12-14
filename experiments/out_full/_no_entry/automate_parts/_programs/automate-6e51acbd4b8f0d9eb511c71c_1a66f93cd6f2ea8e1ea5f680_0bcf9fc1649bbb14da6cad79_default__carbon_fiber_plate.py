import math

import sand3d as s3d


def carbon_fiber_plate_alone():
    b0 = carbon_fiber_plate_body()
    return s3d.assembly("carbon_fiber_plate_alone", b0)


def carbon_fiber_plate_body():
    return s3d.group(
        "carbon_fiber_plate_body",
        s3d.transform(carbon_fiber_plate("carbon_fiber_plate"), x=0, y=0, z=0.5, rx=0, ry=0, rz=0),
    )


def carbon_fiber_plate(
    name,
    w=121.2,
    d=113.2,
    t=1,
    spine_w=39,
    hub_d=20,
    hub_radius=65.82,
    arm_w=12,
    window_size=27,
    window_neck=14.5,
    window_pitch=36,
    small_hole=2.1,
):
    plate = s3d.extrude(name, s3d.rect(spine_w, d, r=5), t, both=True)
    hx = (w - hub_d) / 2
    hy = math.sqrt(hub_radius**2 - hx**2)
    angle = math.degrees(math.atan2(hy, hx))
    arm = s3d.extrude("arm", s3d.rect(hub_radius, arm_w), t, both=True)
    arm = s3d.at(arm, x=hx / 2, y=hy / 2, rz=angle)
    hub = s3d.at(s3d.extrude("motor_pad", s3d.circle(hub_d), t, both=True), x=hx, y=hy)
    quarter = s3d.join(arm, hub)
    half = s3d.join(quarter, s3d.transform(s3d.copy(quarter), mirror="x"))
    s3d.join(plate, half, s3d.transform(s3d.copy(half), mirror="y"))
    tabs = s3d.at(s3d.extrude("tab", s3d.slot(9, 6), t, both=True), on=s3d.grid(2, 1, 42))
    s3d.join(plate, tabs)
    s3d.hole(plate, 3, on=s3d.grid(2, 1, 45))
    cut_windows(plate, window_size, window_neck, window_pitch, t)
    s3d.hole(plate, small_hole, on=s3d.grid(2, 3, 20, window_pitch).move(y=10))
    s3d.hole(plate, small_hole, on=s3d.grid(2, 3, 20, window_pitch).move(y=-10))
    s3d.hole(plate, 3, on=s3d.grid(2, 2, 30, 30))
    s3d.hole(plate, 2.5, on=s3d.grid(2, 2, 28, d - 11))
    motor_holes(plate, hx, hy, small_hole)
    return plate


def cut_windows(plate, size, neck, pitch, t):
    a = size / 2
    b = neck / 2
    outline = s3d.poly(
        [
            (-b, -a),
            (b, -a),
            (b, -b),
            (a, -b),
            (a, b),
            (b, b),
            (b, a),
            (-b, a),
            (-b, b),
            (-a, b),
            (-a, -b),
            (-b, -b),
        ]
    )
    s3d.pocket(plate, outline, depth=t * 2, on=s3d.grid(1, 3, 0, pitch).move(z=t / 2))


def motor_holes(plate, hx, hy, hole_d):
    centers = s3d.grid(2, 2, hx * 2, hy * 2)
    s3d.hole(plate, 4.5, on=centers)
    for frame in centers:
        s3d.hole(plate, hole_d, on=s3d.ring(4, 6, start=5, on=frame))
