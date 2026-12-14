import math

import sand3d as s3d


def spur_gear_alone():
    b0 = spur_gear_body()
    return s3d.assembly("spur_gear_alone", b0)


def spur_gear_body():
    return s3d.group(
        "spur_gear_body",
        s3d.transform(spur_gear("spur_gear"), x=0, y=0, z=4.12, rx=0, ry=0, rz=0),
    )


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
    part = tooth_spaces(
        part, teeth, pitch_radius, space_d, shoulder + thickness, thickness, diameter, tooth_phase
    )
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
    frame = s3d.Frame(
        (0, 0, z), normal=(-math.cos(math.radians(angle)), -math.sin(math.radians(angle)), 0)
    )
    return s3d.hole(part, diameter, on=frame.offset(radius), depth=radius)
