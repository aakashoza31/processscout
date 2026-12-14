import math
import sand3d as s3d


def piano_hinge():
    fixed_leaf = fixed_leaf_body()
    swinging_leaf = hinge_leaf(fixed_leaf, "swinging_leaf", x=26.56, y=-91.57, z=30.49, rx=90)
    pin_carrier = pivot_pin(swinging_leaf, "pin_carrier", z=56.4, ry=90, rz=58.84)
    return s3d.assembly("piano_hinge", fixed_leaf, swinging_leaf, pin_carrier)


def fixed_leaf_body():
    piece = s3d.transform(two_knuckle_leaf("two_knuckle_leaf_piece"), x=-37.1, y=-5.97, z=30.49)
    return s3d.group("fixed_leaf", piece)


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_leaf = s3d.at(swinging_leaf_body(name), on=frame)
    s3d.joint(f"{name}_spin", swinging_leaf, frame, kind="continuous")
    return swinging_leaf


def pivot_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    pin_carrier = s3d.at(pin_carrier_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", pin_carrier, frame, kind="prismatic", range=(0, 119))
    s3d.joint(f"{name}_spin", pin_carrier, frame_2, kind="continuous")
    return pin_carrier


def swinging_leaf_body(name):
    piece = s3d.transform(three_knuckle_leaf(f"{name}_piece"), x=32.94, y=54.47, z=-89.6, rx=-90, rz=58.84)
    return s3d.group(name, piece)


def pin_carrier_body(name):
    piece = s3d.transform(hinge_pin(f"{name}_piece"), z=-150, rx=-90)
    return s3d.group(name, piece)


def two_knuckle_leaf(
    name,
    width=171.69,
    length=292,
    thickness=8,
    barrel_d=41,
    bore_d=25,
    barrel_length=54.4,
    pitch=116.8,
    plate_width=125,
    plate_z=-9,
    axis_x=63.66,
    fixing_d=24,
    fixing_pitch=116,
    fixing_x=-27.84,
    stagger=28,
):
    left = -width / 2
    edge = left + plate_width
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_width, length, r=2), thickness, both=True), x=left + plate_width / 2, z=plate_z
    )
    curl = curled_knuckle(barrel_d, bore_d, barrel_length, edge - axis_x, plate_z, thickness)
    curl = s3d.at(curl, x=axis_x, y=pitch / 2 + barrel_length / 2, rx=90)
    twin = s3d.transform(s3d.copy(curl), mirror="y")
    s3d.join(leaf, curl, twin)
    fixing_holes(leaf, fixing_d, thickness, fixing_pitch, fixing_x, stagger)
    return leaf


def curled_knuckle(outer_d, inner_d, length, edge, z, t):
    outer = outer_d / 2
    inner = inner_d / 2
    a = 250
    b = 190
    c = -120
    outline = s3d.poly(
        [
            (edge, z - t / 2),
            (outer * math.cos(math.radians(a)), outer * math.sin(math.radians(a))),
            s3d.arc((0, 0), outer, start=a, end=b + 360),
            (inner * math.cos(math.radians(b)), inner * math.sin(math.radians(b))),
            s3d.arc((0, 0), inner, start=b, end=c),
            (edge, z + t / 2),
        ]
    )
    return s3d.extrude("curl", outline, length)


def fixing_holes(leaf, d, t, pitch, x, stagger):
    ends = s3d.grid(1, 2, 0, 2 * pitch).move(x=x, z=-5)
    s3d.hole(leaf, d, csk=(d + t, 2 * math.degrees(math.atan(0.5))), on=ends)
    s3d.hole(leaf, d, csk=(d + t, 2 * math.degrees(math.atan(0.5))), on=s3d.Frame((x - stagger, 0, -5)))


def hinge_pin(name, shaft_d=24.5, shaft_l=290, flange_d=41, flange_t=8):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-3)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), rx=90, y=146)
    s3d.join(shaft, flange)
    return shaft


def three_knuckle_leaf(
    name,
    length=292,
    outer_d=41,
    bore_d=25,
    thickness=8,
    knuckle_length=54.4,
    axis_x=-63.66,
    edge_x=85.84,
    leaf_left=-39.16,
    pitch=116.8,
    hole_d=24,
    sink_d=32,
    hole_x=27.84,
    middle_x=55.84,
    hole_pitch=116,
    top_z=-5,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(edge_x - leaf_left, length), thickness, both=True),
        x=(edge_x + leaf_left) / 2,
        z=top_z - thickness / 2,
    )
    curl = curled_section(outer_d, bore_d, thickness, leaf_left - axis_x, knuckle_length, top_z)
    curl = s3d.at(curl, rx=90, x=axis_x)
    s3d.join(plate, s3d.at(curl, on=s3d.grid(1, 3, 0, pitch)))
    mounting_holes(plate, hole_d, sink_d, thickness, hole_x, middle_x, hole_pitch, top_z)
    return plate


def curled_section(outer_d, bore_d, t, reach, length, top_z):
    ro = outer_d / 2
    ri = bore_d / 2
    lip_angle = 15
    inner_angle = 25
    tangent_angle = 90 - lip_angle
    a = math.radians(tangent_angle)
    c = math.radians(lip_angle)
    profile = s3d.poly(
        [
            (reach, top_z),
            (ri * math.cos(a), -ri * math.sin(a)),
            s3d.arc(center=(0, 0), r=ri, start=360 - tangent_angle, end=-inner_angle),
            (ro * math.cos(c), -ro * math.sin(c)),
            s3d.arc(center=(0, 0), r=ro, start=-lip_angle, end=360 - tangent_angle),
            (reach, top_z - t),
        ]
    )
    return s3d.extrude("curl", profile, length, both=True)


def mounting_holes(ob, d, sd, t, x, mx, pitch, top_z):
    angle = 2 * math.degrees(math.atan((sd - d) / (2 * t)))
    s3d.hole(ob, d, csk=(sd, angle), on=s3d.grid(1, 2, 0, 2 * pitch, on=s3d.Frame((x, 0, top_z))))
    s3d.hole(ob, d, csk=(sd, angle), on=s3d.Frame((mx, 0, top_z)))
