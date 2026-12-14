import math
import sand3d as s3d


def locking_latch():
    latch_mechanism = latch_mechanism_body()
    upper_block = block(latch_mechanism, "upper_block", x=0.29, y=0.04, z=317.02, ry=0.1)
    lower_block = spinning_block(upper_block, "lower_block", z=-79.22, rx=-180)
    return s3d.assembly("locking_latch", latch_mechanism, upper_block, lower_block)


def block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_block = s3d.at(upper_block_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", upper_block, frame, kind="continuous")
    return upper_block


def spinning_block(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_block = s3d.at(lower_block_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lower_block, frame, kind="continuous")
    return lower_block


def latch_mechanism_body():
    cam_piece = s3d.transform(cam("latch_mechanism_cam"), x=-12.23, y=0.04, z=363, ry=-20)
    latch_housing_piece = s3d.transform(
        latch_housing("latch_mechanism_latch_housing"), x=0.37, y=0.04, z=339.78, ry=0.1
    )
    pivot_pin_piece = s3d.transform(pivot_pin("latch_mechanism_pivot_pin"), x=2.83, y=0.04, z=361.76, ry=25)
    return s3d.group("latch_mechanism", cam_piece, latch_housing_piece, pivot_pin_piece)


def upper_block_body(name):
    piece = s3d.transform(mounting_block(f"{name}_piece"), z=-39.61)
    return s3d.group(name, piece)


def lower_block_body(name):
    mounting_block_1 = s3d.transform(mounting_block(f"{name}_mounting_block_1"), z=39.61, rx=180)
    mounting_block_2 = s3d.transform(mounting_block(f"{name}_mounting_block_2"), z=198.06, rx=180)
    mounting_block_3 = s3d.transform(mounting_block(f"{name}_mounting_block_3"), z=118.83, rx=180)
    return s3d.group(name, mounting_block_1, mounting_block_2, mounting_block_3)


def cam(
    name,
    w=35.91,
    t=6.6,
    h=17.64,
    diameter=10.16,
    upper_right=6.18,
    upper_left=-5.14,
    lower_right=5.77,
    lower_left=-5.74,
):
    r = diameter / 2
    cz = h / 2 - r
    left = (-w / 2, cz - w / 2 - upper_left + r * math.sqrt(2))
    right = (w / 2, -cz + w / 2 - lower_right - r * math.sqrt(2))
    top_angle = tangent_angle(right, (upper_right, cz), r, 1)
    bottom_angle = tangent_angle(left, (lower_left, -cz), r, 1)
    outline = s3d.poly(
        [
            right,
            s3d.arc(center=(upper_right, cz), r=r, start=top_angle, end=90),
            (upper_left, h / 2),
            s3d.arc(center=(upper_left, cz), r=r, start=90, end=135),
            left,
            s3d.arc(center=(lower_left, -cz), r=r, start=bottom_angle, end=270),
            (lower_right, -h / 2),
            s3d.arc(center=(lower_right, -cz), r=r, start=270, end=315),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)


def tangent_angle(point, center, radius, side):
    dx = point[0] - center[0]
    dy = point[1] - center[1]
    return math.degrees(math.atan2(dy, dx) + side * math.acos(radius / math.hypot(dx, dy)))


def latch_housing(name, w=55.36, d=25.4, h=45.52, corner=6.35, rim=5.08, bevel=10.16, notch=4.57):
    hw, hh = w / 2, h / 2
    profile = s3d.poly(
        [
            (-hw, -hh + bevel),
            (-hw + bevel, -hh),
            (hw - bevel, -hh),
            (hw, -hh + bevel),
            (hw, hh),
            (bevel, hh),
            (0, hh - notch),
            (-bevel, hh),
            (-hw, hh),
        ],
        fillet=corner,
    )
    body = s3d.extrude(name, profile, d, both=True)
    body = round_rims(body, rim)
    return s3d.at(body, rx=90)


def round_rims(body, radius):
    return s3d.fillet(body, radius, edges="top bottom")


def mounting_block(name, w=151.52, d=50.55, h=79.22, wall=10.16):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return mounting_recess(block, w, d, h, wall)


def mounting_recess(block, w, d, h, wall):
    return s3d.pocket(block, s3d.rect(w - 2 * wall, h - 2 * wall), depth=d - wall, on=s3d.bbox(block, "-Y"))


def pivot_pin(name):
    return s3d.extrude(name, s3d.rect(4.73, 5.59), 16.7, both=True)
