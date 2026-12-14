import math
import sand3d as s3d


def butt_hinge():
    fixed_leaf = fixed_leaf_body()
    swinging_leaf = leaf(fixed_leaf, "swinging_leaf", x=5.01, y=16.56, z=77.35, rx=6.12, ry=3.88, rz=-117.94)
    return s3d.assembly("butt_hinge", fixed_leaf, swinging_leaf, swinging_leaf=swinging_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_leaf = s3d.at(swinging_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_leaf, frame, kind="continuous")
    return swinging_leaf


def fixed_leaf_body():
    top_bushing_piece = s3d.transform(
        top_bushing("fixed_leaf_top_bushing"), x=4.09, y=16.49, z=84.57, rx=6.12, ry=3.87, rz=-117.85
    )
    middle_bushing_piece = s3d.transform(
        middle_bushing("fixed_leaf_middle_bushing"), x=8.77, y=16.84, z=47.69, rx=6.12, ry=3.87, rz=-117.85
    )
    hinge_leaf_piece = s3d.transform(
        hinge_leaf("fixed_leaf_hinge_leaf"), x=0.55, y=-5.04, z=46.44, rx=6.12, ry=3.87, rz=-117.85
    )
    bottom_bushing_piece = s3d.transform(
        bottom_bushing("fixed_leaf_bottom_bushing"), x=13.44, y=17.2, z=10.79, rx=6.12, ry=3.87, rz=-117.85
    )
    hinge_pin_piece = s3d.transform(
        hinge_pin("fixed_leaf_hinge_pin"), x=8.61, y=16.83, z=48.95, rx=-6.12, ry=-3.87, rz=62.15
    )
    return s3d.group(
        "fixed_leaf", top_bushing_piece, middle_bushing_piece, hinge_leaf_piece, bottom_bushing_piece, hinge_pin_piece
    )


def swinging_leaf_body(name):
    piece = s3d.transform(knuckle_leaf(f"{name}_piece"), x=19.46, y=0, z=-29.9)
    return s3d.group(name, piece)


def knuckle_leaf(name, w=49.98, t=11.06, h=88.9):
    plate_w = w - 11.06
    plate_t = 2.21
    plate = s3d.at(s3d.extrude(name, s3d.rect(plate_w, plate_t), h, both=True), x=11.06 / 2, y=-1.895)
    mount_frames = [
        s3d.local(plate, x=x - 11.06 / 2, z=z, rx=90) for x, z in ((7.54, 35.71), (16.1, 0), (7.54, -35.71))
    ]
    s3d.hole(plate, 7.01, on=mount_frames)
    upper = s3d.at(s3d.tube("knuckle", 11.06, 5.94, 20.78), x=-19.46, z=9.15)
    lower = s3d.at(s3d.tube("knuckle", 11.06, 5.94, 20.78), x=-19.46, z=-29.95)
    s3d.join(plate, upper, lower)
    return plate


def top_bushing(name, outer_d=11.06, length=14.55, bore_d=5.94):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body


def middle_bushing(name, outer_d=11.06, bore_d=5.94, length=18.31):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body


def hinge_leaf(
    name,
    w=42.47,
    t=4.37,
    h=88.9,
    sheet=2.22,
    corner=6.35,
    hole_d=7.01,
    sink_d=9.55,
    hole_x=3.78,
    middle_x=12.34,
    hole_z=35.71,
    bend_x=-14.66,
    bend_radius=5.08,
    bend_angle=21.3,
    edge_x=-23.22,
    edge_y=-2.97,
    edge_radius=5.53,
):
    front = -t / 2
    plate = bent_leaf(name, w, t, h, sheet, bend_x, bend_radius, bend_angle, edge_x, edge_y, edge_radius)
    round_free_corners(plate, w, t, h, corner)
    mounting_holes(plate, hole_d, sink_d, hole_x, middle_x, hole_z, front)
    return plate


def bent_leaf(name, w, t, h, sheet, x, radius, angle, edge_x, edge_y, edge_radius):
    back = -t / 2 + sheet
    profile = s3d.poly(
        [
            (w / 2, back),
            (x, back),
            s3d.arc(center=(x, back + radius), r=radius, start=270, end=270 - angle),
            s3d.arc(center=(edge_x, edge_y), r=edge_radius, start=69, end=20),
            s3d.arc(center=(x, back - sheet + radius), r=radius, start=270 - angle, end=270),
            (w / 2, back - sheet),
        ]
    )
    return s3d.extrude(name, profile, h, both=True)


def round_free_corners(ob, w, t, h, r):
    right = w / 2
    outline = s3d.poly(
        [
            (-right, -h / 2),
            (right - r, -h / 2),
            s3d.arc(center=(right - r, -h / 2 + r), r=r, start=270, end=360),
            (right, h / 2 - r),
            s3d.arc(center=(right - r, h / 2 - r), r=r, start=0, end=90),
            (-right, h / 2),
        ]
    )
    limit = s3d.at(s3d.extrude("corner_outline", outline, t * 2, both=True), rx=90)
    s3d.intersect(ob, limit)


def mounting_holes(ob, d, sink, x, middle, pitch, front):
    outer = s3d.Frame((x, front, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, d, csk=(sink, 90), on=s3d.grid(1, 2, 0, 2 * pitch, on=outer))
    s3d.hole(ob, d, csk=(sink, 90), on=s3d.Frame((middle, front, 0), normal=(0, -1, 0), up=(0, 0, 1)))


def bottom_bushing(name, outer_d=11.06, bore_d=5.94, length=14.5):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body


def hinge_pin(name, shaft_d=5.94, shaft_l=88.65, head_d=11.06):
    tip_h = (shaft_d - 5.44) / 2
    head_h = 2.54
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=-1.14)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=5.44), z=-45.72)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_h, both=True), z=44.45)
    return s3d.join(shaft, tip, head)
