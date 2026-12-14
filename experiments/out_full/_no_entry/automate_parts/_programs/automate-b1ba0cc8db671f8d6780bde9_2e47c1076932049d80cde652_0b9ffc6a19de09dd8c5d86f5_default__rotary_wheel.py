import math

import sand3d as s3d


def rotary_wheel_alone():
    b0 = rotary_wheel_body()
    return s3d.assembly("rotary_wheel_alone", b0)


def rotary_wheel_body():
    return s3d.group(
        "rotary_wheel_body",
        s3d.transform(rotary_wheel("rotary_wheel"), x=0, y=0, z=22.12, rx=0, ry=0, rz=0),
    )


def rotary_wheel(
    name,
    diameter=100,
    hub_diameter=80,
    thickness=44.24,
    bore_diameter=27,
    rim_height=12.94,
    hub_length=12.77,
    notch_radius=37.09,
    notch_flat=4,
    slot_width=12,
    slot_depth=8,
    small_bore=8,
    middle_bore=18,
    step_z=3.29,
    middle_z=9.18,
    recess_z=19.53,
    recess_d=40.59,
    mouth_d=45.29,
    blend=5,
):
    bottom = -thickness / 2
    top = thickness / 2
    cone_top = top - rim_height
    hub_top = bottom + hub_length
    blend_end_r = hub_diameter / 2 + blend * (1 - math.cos(math.radians(30)))
    blend_end_z = hub_top + blend / 2
    wheel = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (hub_diameter / 2, bottom),
                (hub_diameter / 2, hub_top),
                s3d.arc(center=(hub_diameter / 2 + blend, hub_top), r=blend, start=180, end=150),
                (diameter / 2, cone_top),
                (diameter / 2, top),
                (0, top),
            ]
        ),
    )
    wheel = rim_notches(wheel, diameter, notch_radius, notch_flat, top, hub_top)
    wheel = s3d.hole(wheel, small_bore)
    wheel = s3d.hole(
        wheel, bore_diameter, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)), depth=step_z - bottom
    )
    wheel = s3d.hole(wheel, middle_bore, on=s3d.Frame((0, 0, top)), depth=top - middle_z)
    wheel = s3d.hole(
        wheel, recess_d, on=s3d.Frame((0, 0, top)), depth=top - recess_z, csk=(mouth_d, 84.54)
    )
    slot = s3d.at(s3d.extrude("bottom_slot", s3d.rect(slot_width, diameter), slot_depth), z=bottom)
    wheel = s3d.cut(wheel, slot)
    return cross_drills(wheel, diameter, notch_flat, top, blend)


def rim_notches(ob, diameter, radius, flat, top, bottom, count=8):
    far_y = flat + (diameter - radius) * math.tan(math.radians(90 - 180 / count))
    profile = s3d.poly([(radius, 0), (diameter, 0), (diameter, far_y), (radius, flat)])
    tool = s3d.at(s3d.extrude("rim_notch", profile, top - bottom), z=bottom)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(count, 0)))


def cross_drills(ob, diameter, flat, top, offset):
    ob = s3d.hole(
        ob,
        2.5,
        on=s3d.Frame((-diameter / 2 + offset, 0, top - offset), normal=(0, -1, 0)),
        depth=21.02,
    )
    ob = s3d.hole(
        ob,
        1.5,
        on=s3d.Frame((-diameter / 2, flat, top - 2 * offset), normal=(-1, 0, 0)),
        depth=20.39,
    )
    return ob
