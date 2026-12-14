import math
import sand3d as s3d


def cam_clamp():
    fixed_clamp = fixed_clamp_body()
    actuating_arm = cam(fixed_clamp, "actuating_arm", x=7.86, y=-13.93, z=20.03)
    return s3d.assembly("cam_clamp", fixed_clamp, actuating_arm)


def cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    actuating_arm = s3d.at(actuating_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", actuating_arm, frame, kind="continuous")
    return actuating_arm


def fixed_clamp_body():
    split_clamp_piece = split_clamp("split_clamp")
    split_clamp_piece = s3d.transform(split_clamp_piece, x=-9.16, y=1.58, z=10.03, rx=0, ry=0, rz=0)
    return s3d.group("fixed_clamp", split_clamp_piece)


def actuating_arm_body(name):
    piece = eccentric_cam(f"{name}_piece")
    piece = s3d.transform(piece, x=2.34, y=13.78, z=-10, rx=0, ry=0, rz=6.44)
    return s3d.group(name, piece)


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
    right_foot_x = right_relief_x - math.sqrt((relief_r + corner) ** 2 - (right_relief_y - foot_y) ** 2)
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
            s3d.arc(center=(right_relief_x, right_relief_y), r=relief_r, start=foot_a + 180, end=outer_r + 180),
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


def eccentric_cam(name, thickness=20, outer_d=61.08, inner_d=35.22, end_d=20, tip_d=5.17, bore_d=8, gap=7):
    outer = (-16.67, 2.65)
    inner = (-13.54, 12.37)
    end = (-3.87, -13.43)
    tip = (4.66, 20.84)
    a = direction(outer, end)
    b = direction(outer, tip)
    c = direction(tip, inner) + 360
    d = direction(end, inner)
    profile = s3d.poly(
        [
            s3d.arc(center=outer, r=outer_d / 2, start=a, end=b),
            s3d.arc(center=tip, r=tip_d / 2, start=b, end=c),
            s3d.arc(center=inner, r=inner_d / 2, start=c - 180, end=d - 180),
            s3d.arc(center=end, r=end_d / 2, start=d, end=a + 360),
        ]
    )
    ob = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(ob, bore_d, on=(-2.95, -14.34))
    tool = s3d.at(s3d.extrude("fork_relief", s3d.rect(outer_d, outer_d), gap, both=True), y=-outer_d / 2)
    keep = s3d.at(s3d.extrude("relief_boundary", s3d.circle(29.84), gap, both=True), x=13.96, y=4.21)
    tool = s3d.cut(tool, keep)
    return s3d.cut(ob, tool)


def direction(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
