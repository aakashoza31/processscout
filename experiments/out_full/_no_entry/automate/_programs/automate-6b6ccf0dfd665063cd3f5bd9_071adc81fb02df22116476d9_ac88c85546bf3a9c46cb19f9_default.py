import math
import sand3d as s3d


def folding_knife():
    pivot_hub = pivot_hub_body()
    left_handle = handle(pivot_hub, "left_handle", x=-55.9, y=6.31, z=30.99, rx=-90)
    right_handle = spinning_handle(pivot_hub, "right_handle", x=-55.9, y=-6.39, z=30.99, rx=90)
    blade = spinning_blade(pivot_hub, "blade", x=-55.9, y=-0.04, z=30.99, rx=-90)
    return s3d.assembly("folding_knife", pivot_hub, left_handle, right_handle, blade)


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_handle = s3d.at(left_handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", left_handle, frame, kind="continuous")
    return left_handle


def spinning_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_handle = s3d.at(right_handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", right_handle, frame, kind="continuous")
    return right_handle


def spinning_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade = s3d.at(blade_body(name), on=frame)
    s3d.joint(f"{name}_spin", blade, frame, kind="continuous")
    return blade


def pivot_hub_body():
    pivot_bushing_piece = pivot_bushing("pivot_bushing_piece")
    pivot_bushing_piece = s3d.transform(pivot_bushing_piece, x=-55.9, y=-0.04, z=30.99)
    return s3d.group("pivot_hub", pivot_bushing_piece)


def left_handle_body(name):
    left_handle_piece = left_handle_scale(f"{name}_piece")
    left_handle_piece = s3d.transform(left_handle_piece, x=55.88, y=7.04, z=-2.17, rx=90, ry=0, rz=0)
    return s3d.group(name, left_handle_piece)


def right_handle_body(name):
    right_handle_piece = right_handle_scale(f"{name}_piece")
    right_handle_piece = s3d.transform(right_handle_piece, x=55.88, y=-7.04, z=-2.17, rx=-90, ry=0, rz=0)
    return s3d.group(name, right_handle_piece)


def blade_body(name):
    blade_piece = knife_blade(f"{name}_piece")
    blade_piece = s3d.transform(blade_piece, x=43.44, y=1.01, z=0, rx=90, ry=0, rz=-179.38)
    return s3d.group(name, blade_piece)


def pivot_bushing(name, width=8.89, length=13.21, shaft_d=6.35, shaft_length=10.16, face_d=8.38, letter_size=4.8):
    bevel = (width - face_d) / 2
    r = width / 2
    neck = shaft_d / 2
    end = length / 2
    cone_end = shaft_length / 2 + r - neck
    profile = s3d.poly(
        [
            (0, -end),
            (face_d / 2, -end),
            (r, -cone_end),
            (neck, -shaft_length / 2),
            (neck, shaft_length / 2),
            (r, cone_end),
            (face_d / 2, end),
            (0, end),
        ]
    )
    body = s3d.revolve(name, profile)
    end_mark(body, shaft_d, bevel, end, letter_size)
    return s3d.transform(body, rx=90)


def end_mark(body, diameter, depth, end, size):
    s3d.hole(body, diameter, depth=depth, on=body.face("top"))
    s3d.hole(body, diameter, depth=depth, on=body.face("bottom"))
    lettering = s3d.at(s3d.extrude("identification", s3d.text("RC", size), depth), z=end - depth)
    back = s3d.transform(s3d.copy(lettering), ry=180)
    s3d.join(body, lettering, back)


def left_handle_scale(name, length=147.91, thickness=4.34, height=47.95, eye_d=25.4, eye_outer=34.34, pin_d=6.35):
    eye_x = 55.37
    eye_z = -5.39
    spine = [
        (-70.44, -4),
        (-68, 8),
        (-61, 20),
        (-56, height / 2),
        (-32, 23),
        (-2, 19),
        (28, 14),
        (eye_x, eye_z + eye_outer / 2),
    ]
    relief = [
        (eye_x - eye_outer / 2, eye_z),
        (31, -9),
        (15, -8),
        (-8, -10),
        (-28, -11),
        (-42, -7),
        (-52, -1.3),
        (-60.33, -1.215),
        (-67, -4),
        (-69, -9),
        (-70.44, -4),
    ]
    outline = s3d.poly(
        [
            spine[0],
            s3d.spline(spine),
            s3d.arc(center=(eye_x, eye_z), r=eye_outer / 2, start=90, end=-180),
            s3d.spline(relief),
        ]
    )
    part = s3d.extrude(name, outline, thickness - 0.53, both=True)
    part = eye_bores(part, eye_x, eye_z, eye_d, pin_d)
    return s3d.at(part, rx=90)


def eye_bores(part, eye_x, eye_z, eye_d, pin_d):
    s3d.hole(part, eye_d, on=(eye_x, eye_z))
    s3d.hole(part, pin_d, on=(-55.88, 7.04))
    return part


def right_handle_scale(
    name, length=147.91, thickness=3.81, height=47.95, ring_d=34.34, eye_d=27.94, pin_d=6.35, edge_r=1.27
):
    back = [
        (-70.4, -8.2),
        (-70.8, -2),
        (-67.8, 9),
        (-61.5, 19),
        (-55.9, height / 2),
        (-40, 23.7),
        (-15, 20.8),
        (15, 16.2),
        (40, 12.5),
        (55.37, 11.78),
    ]
    scallop = [
        (39.23, -11.26),
        (24, -7.4),
        (5, -8),
        (-15, -10.3),
        (-30, -10.9),
        (-43, -7.6),
        (-54, -1.9),
        (-62, -1.8),
        (-68, -4),
        (-70.4, -8.2),
    ]
    outline = s3d.poly(
        [s3d.spline(back), s3d.arc(center=(55.37, -5.39), r=ring_d / 2, start=90, end=-160), s3d.spline(scallop)]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = round_scale(plate, edge_r)
    plate = drill_scale(plate, eye_d, pin_d)
    return s3d.at(plate, rx=90, y=-0.263)


def round_scale(plate, radius):
    return s3d.fillet(plate, radius, edges="top")


def drill_scale(plate, eye_d, pin_d):
    s3d.hole(plate, eye_d, on=(55.37, -5.39))
    return s3d.hole(plate, pin_d, on=(-55.88, 7.04), csk=(pin_d + 2 * 1.27, 90))


def knife_blade(
    name,
    length=112.5,
    thickness=5.08,
    height=34.93,
    hole_d=6.35,
    heel_x=43.45,
    heel_z=3.74,
    heel_d=25.08,
    relief_d=16.51,
    relief_x=39,
    relief_z=-17.05,
    slot_bottom=2.47,
    slot_top=5.01,
):
    tip = -length / 2 - 0.3223
    right = heel_x + heel_d / 2
    top = height / 2
    bottom = -top
    outline = s3d.poly(
        [
            (tip, heel_z + 1),
            s3d.spline([(tip, heel_z + 1), (-48, 11), (-37, 13), (-12, 14), (25, 14)]),
            s3d.tangent_arc((27, 16)),
            (27, top),
            (heel_x, top),
            (heel_x, heel_z + heel_d / 2),
            s3d.arc(center=(heel_x, heel_z), r=heel_d / 2, start=90, end=0),
            (right, slot_top),
            (right - hole_d, slot_top),
            (right - hole_d, slot_bottom),
            (right, slot_bottom),
            s3d.arc(center=(heel_x, heel_z), r=heel_d / 2, start=-6, end=-90),
            (relief_x, relief_z + relief_d / 2),
            s3d.arc(center=(relief_x, relief_z), r=relief_d / 2, start=90, end=180),
            (relief_x - relief_d / 2, bottom),
            s3d.spline([(relief_x - relief_d / 2, bottom), (2, -16.5), (-22, -14.5), (-40, -10), (tip, heel_z + 1)]),
        ]
    )
    blade = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    blade = grind(blade, length, thickness, height)
    return s3d.hole(blade, hole_d, on=s3d.Frame((heel_x, 0, -0.54), normal=(0, 1, 0)))


def grind(blade, length, thickness, height):
    section = s3d.poly(
        [
            (-thickness / 2, height / 2),
            (thickness / 2, height / 2),
            (thickness / 2, 0),
            (0, -height / 2),
            (-thickness / 2, 0),
        ]
    )
    tool = s3d.extrude("grind envelope", section, length * 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.intersect(blade, tool)
