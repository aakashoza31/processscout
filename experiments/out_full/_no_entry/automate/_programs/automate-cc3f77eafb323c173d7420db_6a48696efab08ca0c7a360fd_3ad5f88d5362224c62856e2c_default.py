import math
import sand3d as s3d


def rotary_wheel_assembly():
    wheel_support = wheel_support_body()
    inner_rotor = rotor(wheel_support, "inner_rotor", x=-0.04, y=-21.73, z=246.24, rx=90)
    outer_rotor = rotor(wheel_support, "outer_rotor", x=-0.04, y=-4.73, z=246.24, rx=90, piece_rz=37.33)
    return s3d.assembly("rotary_wheel_assembly", wheel_support, inner_rotor, outer_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rotor_body(f"{name}", rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def wheel_support_body():
    spacer_bushing_1 = s3d.transform(tube("spacer_bushing_1", bore=5.5, d=10, length=1.5), x=-64.54, y=6.02, z=134.52)
    mounting_bracket_1 = s3d.transform(
        mounting_bracket("mounting_bracket_1"), x=126.06, y=-4.23, z=246.24, ry=90, rz=90
    )
    mounting_flange_1 = s3d.transform(mounting_flange("mounting_flange_1"), x=-0.04, y=0.27, z=246.24, ry=90)
    mounting_bracket_2 = s3d.transform(
        mounting_bracket("mounting_bracket_2"), x=-0.04, y=-4.23, z=120.13, rx=90, rz=180
    )
    mounting_bracket_3 = s3d.transform(mounting_bracket("mounting_bracket_3"), x=-0.04, y=-4.23, z=372.34, rx=-90)
    wheel_plate_piece = s3d.transform(wheel_plate("wheel_plate"), x=-0.04, y=10.67, z=246.24)
    mounting_flange_2 = s3d.transform(mounting_flange("mounting_flange_2"), x=-0.04, y=-16.73, z=246.24, ry=90)
    spacer_bushing_2 = s3d.transform(tube("spacer_bushing_2", bore=5.5, d=10, length=1.5), x=128.96, y=6.02, z=246.24)
    spacer_bushing_3 = s3d.transform(tube("spacer_bushing_3", bore=5.5, d=10, length=1.5), x=-64.54, y=6.02, z=357.95)
    return s3d.group(
        "wheel_support",
        spacer_bushing_1,
        mounting_bracket_1,
        mounting_flange_1,
        mounting_bracket_2,
        mounting_bracket_3,
        wheel_plate_piece,
        mounting_flange_2,
        spacer_bushing_2,
        spacer_bushing_3,
    )


def rotor_body(name, rz=0):
    piece = s3d.transform(tube(f"{name}_piece", bore=272, d=300, length=10), z=-5, rx=90, rz=rz)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def mounting_bracket(name, w=47.23, d=19.79, h=15, bore_d=5.5, half_angle=10, lip_t=4, base_h=7, bore_y=-2.9):
    outer_r = w / (2 * math.sin(math.radians(half_angle)))
    cy = outer_r - d / 2
    inner_r = (cy - d / 2) / math.cos(math.radians(half_angle))
    base = curved_band(name, outer_r, inner_r, cy, half_angle, base_h, -h / 2)
    lip = curved_band("lip", inner_r + lip_t, inner_r, cy, half_angle, h - base_h, base_h - h / 2)
    part = s3d.join(base, lip)
    return mounting_bore(part, bore_d, bore_y)


def curved_band(name, outer_r, inner_r, cy, half_angle, height, z):
    outline = s3d.poly(
        [
            s3d.arc(center=(0, cy), r=outer_r, start=270 - half_angle, end=270 + half_angle),
            s3d.arc(center=(0, cy), r=inner_r, start=270 + half_angle, end=270 - half_angle),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, height), z=z)


def mounting_bore(part, diameter, y):
    return s3d.hole(part, diameter, on=(0, y))


def mounting_flange(
    name,
    diameter=272,
    thickness=10,
    bore=244,
    hole_d=5.5,
    hole_spacing=111.72,
    hole_z=-64.5,
    countersink=11.2,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, bore, depth=thickness)
    lower = s3d.grid(2, 1, hole_spacing * 2).move(y=hole_z)
    s3d.hole(plate, hole_d, depth=7.15, on=lower, csk=(countersink, 90))
    upper = s3d.local(plate, 0, 129, 0)
    s3d.hole(plate, hole_d, depth=7.15, on=s3d.ring(1, 0, on=upper), csk=(countersink, 90))
    return s3d.at(plate, rx=90)


def wheel_plate(name, diameter=455, thickness=15, bore_d=75, small_d=8):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90, y=3.6)
    face = s3d.Frame((0, -3.9, 0), normal=(0, 1, 0))
    s3d.hole(plate, bore_d, on=face)
    frames = s3d.grid(2, 2, 130, 18, on=face)
    s3d.hole(plate, small_d, on=frames)
    return plate
