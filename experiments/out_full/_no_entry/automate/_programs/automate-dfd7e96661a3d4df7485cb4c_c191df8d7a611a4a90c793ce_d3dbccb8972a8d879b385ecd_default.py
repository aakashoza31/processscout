import sand3d as s3d
import math


def tie_rod_linkage():
    near_bracket = near_bracket_body()
    near_coupler = rod_coupling(
        near_bracket, "near_coupler", x=-49.07, y=-198.41, z=32.37, rx=-108.29, ry=39.44, rz=45.74
    )
    part_c_body = spinning_body(near_coupler, "part_c_body", y=-14, z=8.5, rx=90)
    far_coupler = rod_end_fitting(part_c_body, "far_coupler", z=590, rz=80.74)
    far_bracket = clevis_mount(far_coupler, "far_bracket", x=-8.1, z=4, ry=90, rz=-180)
    return s3d.assembly("tie_rod_linkage", near_bracket, near_coupler, part_c_body, far_coupler, far_bracket)


def rod_coupling(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(coupler_body(name, y=-9, z=8.5, rx=90, ry=0, rz=-90), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-1, 1))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_c_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def rod_end_fitting(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(coupler_body(name, y=0, z=-5, rx=0, ry=90, rz=90), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def clevis_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(far_bracket_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-1.8, 1.8))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def near_bracket_body():
    piece = s3d.transform(
        clevis_bracket("clevis_bracket_1"), x=-57.51, y=-198.87, z=24.81, rx=-40.91, ry=-14.03, rz=-32.4
    )
    return s3d.group("near_bracket", piece)


def coupler_body(name, y=-9, z=8.5, rx=90, ry=0, rz=-90):
    piece = s3d.transform(shaft_coupler(f"{name}_piece"), y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def part_c_body(name):
    piece = s3d.transform(tie_rod(f"{name}_piece"), z=290)
    return s3d.group(name, piece)


def far_bracket_body(name):
    piece = s3d.transform(clevis_bracket(f"{name}_piece"), x=-0.44, y=-7.49, z=-8.1, ry=90, rz=86.64)
    return s3d.group(name, piece)


def clevis_bracket(name, width=18, length=40, height=27, wall=1, floor=2, hole_d=6, roof=10, bore_z=7.5):
    half_w = width / 2
    half_h = height / 2
    inner = half_w - wall
    profile = s3d.poly(
        [
            (-half_w, -half_h),
            (half_w, -half_h),
            (half_w, half_h),
            (inner, half_h),
            (inner, -half_h + 2 * floor),
            (inner - floor, -half_h + floor),
            (-(inner - floor), -half_h + floor),
            (-inner, -half_h + 2 * floor),
            (-inner, half_h),
            (-half_w, half_h),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    part = slope_ends(part, width, length, height, roof)
    return pin_bore(part, width, hole_d, bore_z)


def slope_ends(part, width, length, height, roof):
    end = length / 2
    top = height / 2
    outline = s3d.poly(
        [(-end, -top), (end, -top), (end, top - roof), (end - roof, top), (-end + roof, top), (-end, top - roof)]
    )
    envelope = s3d.at(s3d.extrude("roof envelope", outline, width, both=True), rx=90, rz=90)
    return s3d.intersect(part, envelope)


def pin_bore(part, width, diameter, elevation):
    return s3d.hole(part, diameter, on=s3d.Frame((width / 2, 0, elevation), normal=(1, 0, 0)))


def shaft_coupler(name, length=30, diameter=16):
    large = s3d.extrude("large_shaft", s3d.circle(diameter), length / 3, both=True)
    small = s3d.extrude("small_shaft", s3d.circle(diameter * 14 / 16), length * 2 / 3, both=True)
    large = s3d.at(large, x=-length / 3, ry=90)
    small = s3d.at(small, x=length / 6, ry=90)
    part = s3d.join(large, small)
    s3d.hole(part, 6, on=s3d.Frame(origin=(-9, 0, 0), normal=(0, 1, 0)), depth=16)
    return part


def tie_rod(name):
    ob = s3d.extrude(name, s3d.circle(16.0), 600.0, both=True)
    s3d.hole(ob, 14.0)
    return s3d.at(ob)
