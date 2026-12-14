import math

import sand3d as s3d


def male_clamp_alone():
    b0 = male_clamp_body()
    return s3d.assembly("male_clamp_alone", b0)


def male_clamp_body():
    return s3d.group(
        "male_clamp_body",
        s3d.transform(male_clamp("male_clamp"), x=0, y=0, z=15.05, rx=0, ry=0, rz=0),
    )


def male_clamp(
    name,
    w=22.6,
    d=54.09,
    h=30.1,
    inner_d=32,
    outer_d=40,
    hole_d=4,
    pin_d=5.2,
    cx=8.7,
    cy=2.94,
    ear_x=6.39,
    screw_y=-21.81,
    pin_y=24.45,
    end_angle=110,
    tongue_h=9.2,
    step=0.1,
):
    r = outer_d / 2
    ri = inner_d / 2
    wall = (outer_d - inner_d) / 2
    left = ear_x - wall / 2
    right = ear_x + wall / 2
    outer_end = 360 - math.degrees(math.acos((left - cx) / r))
    inner_end = 360 - math.degrees(math.acos((right - cx) / ri))
    outer_top = (
        cx + r * math.cos(math.radians(end_angle)),
        cy + r * math.sin(math.radians(end_angle)),
    )
    inner_top = (
        cx + ri * math.cos(math.radians(end_angle)),
        cy + ri * math.sin(math.radians(end_angle)),
    )
    outline = s3d.poly(
        [
            outer_top,
            s3d.arc(center=(cx, cy), r=r, start=end_angle, end=outer_end),
            (left, -d / 2),
            (right, -d / 2),
            (right, cy - ri),
            s3d.arc(center=(cx, cy), r=ri, start=inner_end, end=end_angle),
            outer_top,
        ]
    )
    band = s3d.at(s3d.extrude(name, outline, h - step, both=True), z=-step / 2)
    bridge = s3d.at(
        s3d.extrude(
            "tongue",
            s3d.poly(
                [
                    outer_top,
                    inner_top,
                    (cx, pin_y - pin_d / 2),
                    (cx, pin_y),
                    (cx - pin_d / 2, pin_y),
                ]
            ),
            tongue_h,
            both=True,
        ),
        z=step / 2,
    )
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), h - step, both=True), x=cx, y=pin_y, z=step / 2
    )
    s3d.join(band, bridge, pin)
    screw_bore(band, hole_d, right, screw_y, wall, -step / 2)
    grip_teeth(band, ri, cx, cy, h - step, step / 2)
    return band


def screw_bore(ob, diameter, x, y, depth, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, y, z), normal=(1, 0, 0)), depth=depth)


def grip_teeth(ob, r, cx, cy, height, z):
    tooth = s3d.extrude("tooth", s3d.rect(1, 1.16), height, both=True)
    frames = s3d.ring(3, r - 0.25, start=120, angle=60, on=s3d.Frame((cx, cy, z)))
    return s3d.join(ob, s3d.at(tooth, on=frames))
