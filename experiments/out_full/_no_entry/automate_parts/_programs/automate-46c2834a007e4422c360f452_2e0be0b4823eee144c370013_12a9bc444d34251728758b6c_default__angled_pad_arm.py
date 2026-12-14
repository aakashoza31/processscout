import math

import sand3d as s3d


def angled_pad_arm_alone():
    b0 = angled_pad_arm_body()
    return s3d.assembly("angled_pad_arm_alone", b0)


def angled_pad_arm_body():
    return s3d.group(
        "angled_pad_arm_body",
        s3d.transform(angled_pad_arm("angled_pad_arm"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def angled_pad_arm(
    name,
    length=50,
    depth=14,
    height=21,
    web_t=4,
    pad_t=3,
    lip=2,
    small_bore=3.2,
    pad_d=10,
    tip_flat=3.82,
    blend_r=20,
    blend_x=7.3,
    relief_x=11.24,
    relief_y=6.82,
):
    side = arm_side(length, height, tip_flat, blend_r, blend_x, web_t)
    web = s3d.at(s3d.extrude(name, side, web_t, both=True), rx=90, y=-depth / 2 + web_t / 2)
    outline = pad_outline(length, depth, pad_d, relief_x, relief_y)
    upper = s3d.at(s3d.extrude("pad", outline, pad_t), z=height / 2 - lip - pad_t)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    arm = s3d.join(web, upper, lower)
    envelope = s3d.at(s3d.extrude("envelope", side, depth * 2, both=True), rx=90)
    arm = s3d.intersect(arm, envelope)
    s3d.hole(arm, small_bore, on=(length / 2 - pad_d / 2, depth / 10))
    return arm


def arm_side(length, height, tip_flat, blend_r, blend_x, end_r):
    left_r = end_r / 2
    cx = -length / 2 + left_r
    cz = tip_flat / 2
    dx = blend_x - cx
    dz = -height / 2 + 1 - cz
    radius_delta = blend_r - left_r
    theta = math.atan2(dz, dx) + math.acos(-radius_delta / math.hypot(dx, dz))
    a = math.degrees(theta)
    return s3d.poly(
        [
            (cx - left_r, -cz),
            (cx - left_r, cz),
            s3d.arc((cx, cz), left_r, 180, a),
            (blend_x + blend_r * math.cos(theta), -height / 2 + 1 + blend_r * math.sin(theta)),
            s3d.arc((blend_x, -height / 2 + 1), blend_r, a, 90),
            (length / 2 - end_r, height / 2),
            s3d.arc((length / 2 - end_r, height / 2 - end_r), end_r, 90, 0),
            (length / 2, -height / 2 + end_r),
            s3d.arc((length / 2 - end_r, -height / 2 + end_r), end_r, 0, -90),
            (blend_x, -height / 2),
            s3d.arc((blend_x, height / 2 - 1), blend_r, -90, -a),
            (cx + left_r * math.cos(theta), -cz - left_r * math.sin(theta)),
            s3d.arc((cx, -cz), left_r, -a, -180),
        ]
    )


def pad_outline(length, depth, pad_d, relief_x, relief_y):
    r = pad_d / 2
    center_x = length / 2 - r
    center_y = depth / 2 - r
    join_angle = math.degrees(math.atan2(relief_y - center_y, relief_x - center_x))
    slope_angle = 80
    return s3d.poly(
        [
            (-length / 2, -depth / 2),
            (length / 2, -depth / 2),
            (length / 2, center_y),
            s3d.arc((center_x, center_y), r, 0, join_angle),
            s3d.arc((relief_x, relief_y), r, join_angle - 180, -100),
            (-length / 2, -depth / 2),
        ]
    )
