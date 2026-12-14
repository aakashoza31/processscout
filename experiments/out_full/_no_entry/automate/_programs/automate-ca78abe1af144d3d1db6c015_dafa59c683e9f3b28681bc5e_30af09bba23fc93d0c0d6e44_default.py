import math
import sand3d as s3d


def rotary_mount():
    part_b = part_b_body()
    rotor = spinning_rotor(part_b, "rotor", x=-102.98, y=-200.92, z=48.34, rx=170.03, ry=-0.71, rz=85.94)
    return s3d.assembly("rotary_mount", part_b, rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def part_b_body():
    saddle_bracket_piece = s3d.transform(
        saddle_bracket("saddle_bracket_piece"), x=50.88, y=-175.52, z=89.98, rx=0, ry=-10, rz=0
    )
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=-67.21, y=-200.92, z=46.59, rx=0, ry=-10, rz=0
    )
    spacer_washer_piece = s3d.transform(
        spacer_washer("spacer_washer_piece"), x=-102.7, y=-200.92, z=46.78, rx=0, ry=-10, rz=0
    )
    angle_bracket_piece = s3d.transform(
        angle_bracket("angle_bracket_piece"), x=261.23, y=343.84, z=39.07, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "part_b_body", saddle_bracket_piece, mounting_plate_piece, spacer_washer_piece, angle_bracket_piece
    )


def rotor_body(name):
    rotor_piece = s3d.transform(rotary_wheel(f"{name}_piece"), x=0, y=0, z=-6.35, rx=0, ry=0, rz=0)
    return s3d.group(name, rotor_piece)


def saddle_bracket(
    name,
    w=82.55,
    d=88.9,
    h=34.93,
    t=3.175,
    bore_d=50.8,
    saddle_z=23.81,
    small_d=6.35,
    large_d=9.525,
    hole_x=28.575,
    hole_y=25.4,
    large_x=31.75,
):
    part = bent_channel(name, w, d, h, t)
    part = saddle_bore(part, bore_d, saddle_z, d)
    part = mounting_holes(part, small_d, large_d, hole_x, hole_y, large_x, h)
    return part


def bent_channel(name, w, d, h, t):
    a = d / 2
    b = -h / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-a, top),
            (-a, b + t),
            s3d.arc(center=(-a + t, b + t), r=t, start=180, end=270),
            (a - t, b),
            s3d.arc(center=(a - t, b + t), r=t, start=270, end=360),
            (a, top),
            (a - t, top),
            (a - t, b + 2 * t),
            s3d.arc(center=(a - 2 * t, b + 2 * t), r=t, start=0, end=-90),
            (-a + 2 * t, b + t),
            s3d.arc(center=(-a + 2 * t, b + 2 * t), r=t, start=270, end=180),
            (-a + t, top),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)


def saddle_bore(part, diameter, elevation, depth):
    frame = s3d.Frame((0, -depth / 2, elevation), normal=(0, -1, 0))
    return s3d.hole(part, diameter, on=frame)


def mounting_holes(part, small_d, large_d, x, y, large_x, h):
    frame = s3d.Frame((0, 0, h / 2))
    part = s3d.hole(part, small_d, on=s3d.grid(2, 2, 2 * x, 2 * y, on=frame))
    return s3d.hole(part, large_d, on=s3d.grid(2, 1, 2 * large_x, on=frame))


def mounting_plate(name, w=482.6, d=330.2, t=9.525):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate_holes(plate, w, d)
    return plate


def plate_holes(plate, w, d):
    pattern = s3d.grid(2, 2, 57.2, 50.8).move(x=123.8, y=25.4)
    s3d.hole(plate, 6, on=pattern)
    s3d.hole(plate, 8, on=(-34.5, 0))


def spacer_washer(name):
    ob = s3d.extrude(name, s3d.circle(12.7), 3.18, both=True)
    s3d.hole(ob, 7.94)
    return s3d.at(ob)


def rotary_wheel(name, diameter=88.9, thickness=12.7, bore_d=7.94, groove_d=81.28, groove_r=3.97):
    wheel = grooved_rim(name, diameter / 2, thickness / 2, groove_d / 2, groove_r)
    s3d.hole(wheel, bore_d)
    return wheel


def grooved_rim(name, radius, half_height, groove_radius, round_r):
    profile = s3d.poly(
        [
            (0, -half_height),
            (radius, -half_height),
            (radius, -round_r),
            (groove_radius, -round_r),
            s3d.arc(center=(groove_radius, 0), r=round_r, start=270, end=90),
            (radius, round_r),
            (radius, half_height),
            (0, half_height),
        ]
    )
    return s3d.revolve(name, profile)


def angle_bracket(name, w=88.9, d=44.45, h=76.2):
    t = 7.94
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w, d), t, both=True), z=-h / 2 + t / 2)
    upright = s3d.at(s3d.extrude("upright", s3d.rect(w, t), h, both=True), y=-d / 2 + t / 2)
    part = s3d.join(foot, upright)
    s3d.hole(part, 6.35, on=s3d.grid(3, 1, 31.75).move(y=11.11, z=-h / 2), depth=t)
    s3d.hole(part, 7.94, on=s3d.Frame((0, -18.26, 12.7), normal=(0, -1, 0)), depth=t)
    s3d.hole(
        part,
        9.53,
        on=s3d.grid(3, 1, 31.75).move(y=-1.59, z=-h / 2 + t),
        depth=3.18,
        cbore=(9.53, 3.18),
    )
    return part
