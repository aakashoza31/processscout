import math

import sand3d as s3d


def cart_chassis_alone():
    b0 = cart_chassis_body()
    return s3d.assembly("cart_chassis_alone", b0)


def cart_chassis_body():
    return s3d.group(
        "cart_chassis_body",
        s3d.transform(cart_chassis("cart_chassis"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def cart_chassis(
    name,
    w=115.35,
    d=284.36,
    t=25.4,
    lug_left=-49.83,
    lug_right=48.01,
    lug_y=-116.6,
    lug_top=-88.35,
    neck_left=-13.15,
    neck_right=20.9,
    bar_left=-21.6,
    bar_right=30.97,
    bar_low=79.2,
    bar_high=108.15,
    nose_x=3.71,
    nose_y=121.16,
    nose_d=42.05,
    rib_left=-18.3,
    rib_right=26.7,
    rib_length=103.2,
):
    outline = s3d.poly(
        [
            (-w / 2, 21),
            (-w / 2, -72.85),
            (-43, lug_top),
            (lug_left, lug_top),
            (lug_left, lug_y),
            (-17.7, lug_y),
            (4.5, -d / 2),
            (23, lug_y),
            (lug_right, lug_y),
            (lug_right, lug_top),
            (42, lug_top),
            (53.6, -74),
            (w / 2, 21),
            (27, 45),
            (neck_right, 62),
            (neck_right, bar_low),
            (bar_right, bar_low),
            (bar_right, bar_high),
            (neck_right, bar_high),
            (nose_x + nose_d / 2 * 0.866, nose_y + nose_d / 4),
            s3d.arc(center=(nose_x, nose_y), r=nose_d / 2, start=30, end=150),
            (neck_left, bar_high),
            (bar_left, bar_high),
            (bar_left, bar_low),
            (neck_left, bar_low),
            (neck_left, 62),
            (-19, 45),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-t)
    rib = raised_web("web", rib_left, rib_right, rib_length, t)
    return s3d.join(base, rib)


def raised_web(name, left, right, length, height):
    return s3d.extrude(
        name, s3d.poly([(left, 0), (right, 0), ((left + right) / 2, -length)]), height
    )
