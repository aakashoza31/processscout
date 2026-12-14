import math

import sand3d as s3d


def split_clamp_alone():
    b0 = split_clamp_body()
    return s3d.assembly("split_clamp_alone", b0)


def split_clamp_body():
    return s3d.group(
        "split_clamp_body",
        s3d.transform(split_clamp("split_clamp"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def split_clamp(
    name,
    width=35,
    height=47,
    thickness=20,
    bore=21.8,
    clamp_bore=6.25,
    ring_y=6,
    corner=2,
    left_wall=-9,
    slot_left=-2,
    slot_right=1.5,
    left_neck_y=-11.12,
    right_relief_x=17.02,
    right_relief_y=-15.52,
    relief_r=10,
):
    bottom = ring_y + width / 2 - height
    foot_y = bottom + corner
    left_inner_x = slot_left - corner
    right_inner_x = slot_right + corner
    left_inner_y = ring_y - math.sqrt((bore / 2 + corner) ** 2 - left_inner_x**2)
    right_inner_y = ring_y - math.sqrt((bore / 2 + corner) ** 2 - right_inner_x**2)
    neck_x = left_wall - corner * 2
    right_foot_x = right_relief_x - math.sqrt(
        (relief_r + corner) ** 2 - (right_relief_y - foot_y) ** 2
    )
    la = math.degrees(math.atan2(ring_y - left_inner_y, -left_inner_x))
    ra = math.degrees(math.atan2(ring_y - right_inner_y, -right_inner_x))
    outer_l = math.degrees(math.atan2(left_neck_y - ring_y, neck_x))
    outer_r = math.degrees(math.atan2(right_relief_y - ring_y, right_relief_x))
    foot_a = math.degrees(math.atan2(right_relief_y - foot_y, right_relief_x - right_foot_x))
    outline = s3d.poly(
        [
            (left_wall + corner, bottom),
            (left_inner_x, bottom),
            s3d.arc(center=(left_inner_x, foot_y), r=corner, start=-90, end=0),
            (slot_left, left_inner_y),
            s3d.arc(center=(left_inner_x, left_inner_y), r=corner, start=0, end=la),
            s3d.arc(center=(0, ring_y), r=bore / 2, start=la - 180, end=ra - 180 - 360),
            s3d.arc(center=(right_inner_x, right_inner_y), r=corner, start=ra, end=180),
            (slot_right, foot_y),
            s3d.arc(center=(right_inner_x, foot_y), r=corner, start=180, end=270),
            (right_foot_x, bottom),
            s3d.arc(center=(right_foot_x, foot_y), r=corner, start=-90, end=foot_a),
            s3d.arc(
                center=(right_relief_x, right_relief_y),
                r=relief_r,
                start=foot_a + 180,
                end=outer_r + 180,
            ),
            s3d.arc(center=(0, ring_y), r=width / 2, start=outer_r, end=outer_l + 360),
            s3d.arc(center=(neck_x, left_neck_y), r=corner * 2, start=outer_l + 180, end=0),
            (left_wall, foot_y),
            s3d.arc(center=(left_wall + corner, foot_y), r=corner, start=180, end=270),
        ]
    )
    solid = s3d.extrude(name, outline, thickness, both=True)
    return cross_bore(solid, clamp_bore, -15.75)


def cross_bore(solid, diameter, y):
    return s3d.hole(solid, diameter, on=s3d.local(solid, 0, y, 0, 0, 90, 0))
