import math
import sand3d as s3d


def gear_mount():
    fixed_bracket = fixed_bracket_body()
    gear_rotor = gear(fixed_bracket, "gear_rotor", x=-0.05, y=-3.17, z=29.65, rx=90, ry=-5.85)
    return s3d.assembly("gear_mount", fixed_bracket, gear_rotor)


def gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gear_rotor = s3d.at(gear_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", gear_rotor, frame, kind="continuous")
    return gear_rotor


def fixed_bracket_body():
    gear_bracket_piece = gear_bracket("gear_bracket_piece")
    gear_bracket_piece = s3d.transform(gear_bracket_piece, x=-0.05, y=-1.42, z=20.15)
    return s3d.group("fixed_bracket", gear_bracket_piece)


def gear_rotor_body(name):
    gear_rotor_piece = spur_gear(f"{name}_piece")
    gear_rotor_piece = s3d.transform(gear_rotor_piece, x=-0.06, y=-0.02, z=-4.1)
    return s3d.group(name, gear_rotor_piece)


def spur_gear(
    name,
    diameter=22,
    thickness=3.2,
    hub_d=11.9,
    hub_h=5,
    bore_d=3.9,
    teeth=15,
    pitch_radius=9.38,
    space_d=3.2,
    groove_depth=2.1,
    groove_h=1,
    cross_d=2.8,
    cross_angle=20.5,
    tooth_phase=-1.5,
):
    bottom = -(hub_h + thickness) / 2
    shoulder = bottom + hub_h
    mid = shoulder + thickness / 2
    rim_r = diameter / 2 - thickness / 2
    profile = s3d.poly(
        [
            (0, shoulder),
            (rim_r, shoulder),
            s3d.arc(center=(rim_r, mid), r=thickness / 2, start=-90, end=90),
            (0, shoulder + thickness),
        ]
    )
    part = s3d.revolve(name, profile)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_h), z=bottom)
    part = s3d.join(part, hub)
    part = tooth_spaces(part, teeth, pitch_radius, space_d, shoulder + thickness, thickness, diameter, tooth_phase)
    part = rim_groove(part, diameter / 2, groove_depth, groove_h, mid)
    part = s3d.hole(part, bore_d)
    part = radial_bore(part, cross_d, hub_d / 2, bottom + hub_h / 2, cross_angle)
    return part


def tooth_spaces(part, count, radius, diameter, top, depth, outer, phase):
    frames = s3d.ring(count, radius, start=phase).move(z=top)
    part = s3d.hole(part, diameter, depth=depth, on=frames)
    tool = s3d.at(
        s3d.extrude("open_space", s3d.rect(outer / 2, diameter), depth),
        x=radius + outer / 4,
        z=top - depth,
    )
    return s3d.cut(part, s3d.at(tool, on=s3d.ring(count, 0, start=phase)))


def rim_groove(part, radius, depth, height, z):
    profile = s3d.poly(
        [
            (radius - depth, z - height / 2),
            (radius + height, z - height / 2),
            (radius + height, z + height / 2),
            (radius - depth, z + height / 2),
        ]
    )
    return s3d.cut(part, s3d.revolve("rim_groove", profile))


def radial_bore(part, diameter, radius, z, angle):
    frame = s3d.Frame((0, 0, z), normal=(-math.cos(math.radians(angle)), -math.sin(math.radians(angle)), 0))
    return s3d.hole(part, diameter, on=frame.offset(radius), depth=radius)


def gear_bracket(
    name,
    w=26.9,
    d=7,
    h=40,
    wall=1.75,
    channel_w=19.9,
    cradle_d=23.89,
    axle_d=4.7,
    tongue_w=12,
    relief_d=3.2,
    axle_z=9.5,
    relief_x=6.65,
    relief_z=-6.08,
    relief_angle=10,
):
    ob = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    ob = open_channel(ob, w, d, h, wall, channel_w)
    tongue = s3d.at(s3d.extrude("tongue", s3d.rect(tongue_w, d - wall), h / 2), y=wall / 2, z=-h / 2)
    s3d.pocket(tongue, s3d.circle(cradle_d), depth=d - wall, on=s3d.Frame((0, d / 2, axle_z), (0, 1, 0)))
    ob = s3d.join(ob, tongue)
    s3d.hole(ob, axle_d, on=s3d.Frame((0, -d / 2, axle_z), (0, 1, 0)))
    ob = reliefs(ob, relief_d, h, relief_x, relief_z, relief_angle)
    return ob


def open_channel(ob, width, depth, height, wall, mouth_w):
    channel = s3d.extrude("channel", s3d.rect(width - 2 * wall, depth - 2 * wall, r=1.5), height)
    channel = s3d.at(channel, z=-height / 4)
    mouth = s3d.at(s3d.extrude("mouth", s3d.rect(mouth_w, depth / 2), height), y=depth / 4, z=-height / 4)
    return s3d.cut(ob, channel, mouth)


def reliefs(ob, diameter, height, x, z, angle):
    slope = math.tan(math.radians(angle))
    bottom_x = x + (-height / 2 - z) * slope
    right = s3d.Frame((bottom_x, 0.25, -height / 2), (slope, 0, 1))
    left = s3d.Frame((-bottom_x, 0.25, -height / 2), (-slope, 0, 1))
    s3d.hole(ob, diameter, on=right)
    s3d.hole(ob, diameter, on=left)
    return ob
