import math
import sand3d as s3d


def gear_tensioner():
    support = support_body()
    carriage = sliding_carriage_(support, "carriage", x=20, y=-8.8, z=11.53, rx=-90)
    left_pinion = pinion_pair(carriage, "left_pinion", x=-40, z=33.89)
    right_pinion = pinion_pair(carriage, "right_pinion", z=23.89, rx=180, rz=-11.95, piece_rx=180, piece_rz=0)
    return s3d.assembly("gear_tensioner", support, carriage, left_pinion, right_pinion)


def sliding_carriage_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-32.9, 0))
    return carriage


def pinion_pair(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rx=0, piece_rz=-83.63):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pinion = s3d.at(pinion_body(name, rx=piece_rx, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", pinion, frame, kind="continuous")
    return pinion


def support_body():
    support_arm_piece = support_arm("support_arm_piece")
    support_arm_piece = s3d.transform(support_arm_piece, y=-12.1, z=11.4)
    return s3d.group("support", support_arm_piece)


def carriage_body(name):
    carriage_piece = sliding_carriage(f"{name}_piece")
    carriage_piece = s3d.transform(carriage_piece, x=-20, z=25.23, rx=-90)
    return s3d.group(name, carriage_piece)


def pinion_body(name, rx=0, rz=-83.63):
    pinion_piece = pinion(f"{name}_piece")
    pinion_piece = s3d.transform(pinion_piece, z=-5, rx=rx, rz=rz)
    return s3d.group(name, pinion_piece)


def pinion(name, d=20, h=10, bore=5, socket_flat=9, recess_d=12, recess_depth=2, base=4, scallop_d=4, rounding=0.5):
    part = s3d.extrude(name, s3d.circle(d), h, both=True)
    part = scallops(part, scallop_d, d / 2, rounding)
    part = stepped_socket(part, bore, socket_flat, recess_d, h, base, recess_depth)
    return part


def scallops(part, diameter, radius, rounding):
    part = s3d.hole(part, diameter, on=s3d.ring(12, radius))
    return s3d.fillet(part, rounding)


def stepped_socket(part, bore, flats, recess_d, height, base, recess_depth):
    part = s3d.hole(part, bore)
    socket_profile = s3d.polygon(6, flats / math.cos(math.radians(30)))
    tool = s3d.at(s3d.extrude("hex socket", socket_profile, height - base), z=-height / 2 + base, rz=30)
    part = s3d.cut(part, tool)
    return s3d.hole(part, recess_d, on=s3d.bbox(part, "+Z"), depth=recess_depth)


def support_arm(
    name,
    length=125.33,
    width=26.6,
    thickness=20,
    ear_r=5,
    tip_r=2.5,
    neck=35,
    ear_x=45,
    outer_x=47.02,
    hole_pitch=100,
    hole_d=9,
    hole_y=-2.99,
    cross_d=5,
    cross_pitch=40,
):
    front = width / 2 - 2 * ear_r
    ear_y = width / 2 - ear_r
    tip_y = -width / 2 + tip_r
    tip_x = length / 2 - tip_r
    half = rounded_half(name, thickness, width, front, ear_y, tip_y, tip_x, neck, ear_x, outer_x, ear_r, tip_r)
    arm = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    s3d.hole(arm, hole_d, on=s3d.grid(2, 1, hole_pitch).move(y=hole_y))
    return cross_bores(arm, cross_d, cross_pitch, front)


def rounded_half(name, thickness, width, front, ear_y, tip_y, tip_x, neck, ear_x, outer_x, ear_r, tip_r):
    flank_angle = 30
    rear_angle = -100
    tip_start = (
        tip_x + tip_r * math.cos(math.radians(flank_angle)),
        tip_y + tip_r * math.sin(math.radians(flank_angle)),
    )
    tip_end = (tip_x + tip_r * math.cos(math.radians(rear_angle)), tip_y + tip_r * math.sin(math.radians(rear_angle)))
    rear = -width / 4
    outline = s3d.poly(
        [
            (0, front),
            (neck, front),
            s3d.arc(center=(neck, ear_y), r=ear_r, start=270, end=360),
            s3d.arc(center=(ear_x, ear_y), r=ear_r, start=180, end=90),
            (outer_x, width / 2),
            s3d.arc(center=(outer_x, ear_y), r=ear_r, start=90, end=flank_angle),
            tip_start,
            s3d.arc(center=(tip_x, tip_y), r=tip_r, start=flank_angle, end=rear_angle),
            s3d.spline([tip_end, (neck, rear - width / 20), (0, rear)], tangents=((-1, 0), (-1, 0))),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def cross_bores(arm, diameter, pitch, front):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, front, 0), normal=(0, -1, 0)))
    return s3d.hole(arm, diameter, on=frames)


def sliding_carriage(
    name,
    width=77,
    depth=17,
    height=20,
    leg=9,
    bar_depth=7,
    corner=7,
    toe=3,
    edge=1,
    y_shift=-0.16,
    hole_d=5,
    bore=23,
    pitch=40,
):
    x = width / 2
    y = depth / 2 + y_shift
    inner = x - leg
    back = y - bar_depth
    bottom = y - depth
    outline = s3d.poly(
        [
            (-x + corner, y),
            (x - corner, y),
            s3d.arc(center=(x - corner, back), r=corner, start=90, end=0),
            (x, bottom + toe),
            s3d.arc(center=(x - toe, bottom + toe), r=toe, start=0, end=-90),
            (inner + toe, bottom),
            s3d.arc(center=(inner + toe, bottom + toe), r=toe, start=270, end=180),
            (inner, back),
            (-inner, back),
            (-inner, bottom + toe),
            s3d.arc(center=(-inner - toe, bottom + toe), r=toe, start=0, end=-90),
            (-x + toe, bottom),
            s3d.arc(center=(-x + toe, bottom + toe), r=toe, start=270, end=180),
            (-x, back),
            s3d.arc(center=(-x + corner, back), r=corner, start=180, end=90),
        ]
    )
    part = s3d.extrude(name, outline, height, both=True)
    carriage_bores(part, pitch, bore, hole_d, back, y, depth - bar_depth - edge)
    return s3d.fillet(part, edge, edges="top bottom")


def carriage_bores(part, pitch, bore, hole_d, back, front, relief_depth):
    s3d.hole(part, hole_d, on=s3d.grid(2, 1, pitch).move(y=front).turn(rx=90))
    s3d.hole(part, bore, depth=relief_depth, on=s3d.grid(2, 1, pitch).move(y=back).turn(rx=-90))
    return part
