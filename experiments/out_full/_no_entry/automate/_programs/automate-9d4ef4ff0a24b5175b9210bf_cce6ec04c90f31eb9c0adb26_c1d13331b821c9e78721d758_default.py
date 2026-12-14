import math
import sand3d as s3d


def pruning_shears():
    part_b = part_b_body()
    part_a_body = shear_blade(part_b, "part_a_body", x=44.34, y=-1.45, z=16.52, rx=90)
    return s3d.assembly("pruning_shears", part_b, part_a_body)


def shear_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(part_a_body_fn(f"{name}_part_a"), on=frame)
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def part_b_body():
    upper_handle_piece = s3d.transform(upper_handle("part_b_body_upper_handle"), x=0.04, y=2.28, z=16.52)
    fixed_blade_piece = s3d.transform(fixed_blade("part_b_body_fixed_blade"), x=-6.66, y=0.05, z=21.22)
    lower_handle_piece = s3d.transform(lower_handle("part_b_body_lower_handle"), x=0.04, y=-2.18, z=16.52)
    pivot_pin_piece = s3d.transform(pivot_pin("part_b_body_pivot_pin"), x=44.34, y=0.05, z=16.52)
    return s3d.group("part_b_body", upper_handle_piece, fixed_blade_piece, lower_handle_piece, pivot_pin_piece)


def part_a_body_fn(name):
    part_a_body_piece = s3d.transform(part_a(f"{name}_piece"), x=-39.75, y=-2.96, z=-1.5, rx=-90, rz=180)
    return s3d.group(name, part_a_body_piece)


def part_a(name, length=100.5, thickness=3, height=25, heel_radius=10.5, bore_d=4, hole_pitch=12):
    heel_x = -length / 2 + heel_radius
    bottom = -13.46
    top = bottom + height
    heel_z = bottom + heel_radius
    tip_x = length / 2
    flat_end = heel_x + hole_pitch
    tip_z = (top + bottom) / 2
    outline = s3d.poly(
        [
            (heel_x, bottom),
            s3d.arc(center=(heel_x, heel_z), r=heel_radius, start=270, end=90),
            (heel_x, top),
            (flat_end, top),
            s3d.spline([(flat_end, top), (12, 7.8), (tip_x, tip_z)], tangents=((1, 0), (1, -0.27))),
            s3d.spline([(tip_x, tip_z), (12, -9.7), (flat_end, bottom)], tangents=((-1, -0.27), (-1, 0))),
        ]
    )
    blade = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    blade = grind_blade(blade, flat_end, bottom, top, tip_x, tip_z, thickness, height)
    return drill_heel(blade, heel_x, heel_z, bore_d, hole_pitch, thickness)


def grind_blade(blade, start, bottom, top, tip, tip_z, t, h):
    bevel_z = bottom + h * 0.6
    sections = [
        s3d.station(start, 2 * (bevel_z - bottom), t, x=-bevel_z, n=1),
        s3d.station(0, 2 * (h * 0.68), t, x=-(bevel_z + h * 0.12), n=1),
        s3d.station(tip / 2, 2 * (h * 0.5), t, x=-(bevel_z + h * 0.22), n=1),
        s3d.station(tip, 0.01, 0.01, x=-tip_z, n=1),
    ]
    lower = s3d.at(s3d.loft("ground", *sections), ry=90)
    upper_profile = s3d.poly(
        [
            (start, bottom),
            (start, top + h),
            (tip, top + h),
            (tip, tip_z),
            (tip / 2, bevel_z + h * 0.22),
            (0, bevel_z + h * 0.12),
            (start, bevel_z),
        ]
    )
    upper = s3d.at(s3d.extrude("spine", upper_profile, t, both=True), rx=90)
    heel = s3d.at(s3d.extrude("heel mask", s3d.rect(h * 2, h * 2), t, both=True), rx=90, x=start - h)
    envelope = s3d.join(heel, upper, lower)
    return s3d.intersect(blade, envelope)


def drill_heel(blade, x, z, d, pitch, t):
    face = s3d.Frame((x, -t / 2, z), normal=(0, -1, 0))
    s3d.hole(blade, d, on=face)
    s3d.hole(blade, d * 0.75, on=s3d.grid(1, 2, 0, pitch, on=face), depth=t / 2)
    return blade


def upper_handle(name, w=115.67, t=5, h=31.05, bore_d=4, rim=5):
    handle = handle_blank(name, w, h, t, rim)
    handle = s3d.at(handle, rx=90, y=0.73)
    handle = s3d.transform(handle, mirror="y")
    s3d.hole(handle, bore_d, on=s3d.Frame((44.3, 4.27, -0.01), normal=(0, 1, 0)))
    return handle


def handle_blank(name, w, h, t, rim):
    top = h / 2 - 1
    outline = s3d.poly(
        [
            (-52.7, top),
            (44.3, top),
            s3d.arc(center=(44.3, 1.99), r=12.5, start=90, end=0),
            (56.8, -2.01),
            s3d.arc(center=(44.3, -2.01), r=12.5, start=0, end=-80),
            s3d.spline(
                [
                    (46.47, -14.32),
                    (42, -10.5),
                    (35, -7.5),
                    (29, -6.4),
                    (22, -7.4),
                    (15, -10.5),
                    (11, -10.7),
                    (-5, -7.3),
                    (-24, -4.7),
                    (-43, -4.0),
                    (-51.64, -5.1),
                ]
            ),
            s3d.arc(center=(-51.64, -0.1), r=rim, start=-90, end=-174),
            (-57.7, 8.99),
            s3d.arc(center=(-52.7, 9.49), r=rim, start=180, end=90),
        ]
    )
    return s3d.extrude(name, outline, t, taper=25)


def fixed_blade(name, width=102, thickness=3, height=19.59):
    half = width / 2
    top = height / 2
    ledge = top - 4
    profile = s3d.poly(
        [
            (-half, ledge),
            (-half, top - 2),
            (-half + 2, top),
            (half, top),
            (half, ledge),
            (-half + 11, ledge),
            (-half + 9, -top + 3),
            (-half + 7, -top),
            (-half + 4, -top),
            (-half + 1, -top + 3),
        ],
        fillet=1.5,
    )
    blade = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(blade, rx=90)


def lower_handle(name, length=115.67, thickness=5, height=31.05, rim=5, bore=4):
    left = -length / 2 + rim
    top = height / 2 - 1
    end = 44.3
    profile = s3d.poly(
        [
            (left, top),
            (end, top),
            s3d.arc(center=(end, -0.01), r=top + 0.01, start=90, end=-90),
            s3d.spline([(end, -top - 0.02), (36, -9), (26, -8), (13.26, -11.31)], tangents=((-1, 1), (-1, 0))),
            s3d.spline([(13.26, -11.31), (-20, -5.5), (-51.64, -5.1)], tangents=((-1, 0.2), (-1, 0))),
            s3d.arc(center=(-51.64, -0.1), r=rim, start=270, end=180),
            (-length / 2, top - rim),
            s3d.arc(center=(left, top - rim), r=rim, start=180, end=90),
        ]
    )
    ob = s3d.extrude(name, profile, thickness * 2)
    ob = round_rim(ob, rim, thickness)
    ob = s3d.at(ob, rx=90, y=thickness + 0.73)
    return drill_pivot(ob, bore, end, thickness)


def round_rim(ob, radius, thickness):
    ob = s3d.fillet(ob, radius, edges="top")
    return s3d.split(ob, s3d.Frame((0, 0, thickness)), keep="above")


def drill_pivot(ob, diameter, x, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -4.27, -0.01), normal=(0, -1, 0)), depth=depth)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.0), 13.0, both=True), rx=90)
