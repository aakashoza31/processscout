import math

import sand3d as s3d


def cooling_fan_alone():
    b0 = cooling_fan_body()
    return s3d.assembly("cooling_fan_alone", b0)


def cooling_fan_body():
    return s3d.group(
        "cooling_fan_body",
        s3d.transform(cooling_fan("cooling_fan"), x=0, y=0, z=112, rx=0, ry=0, rz=0),
    )


def cooling_fan(
    name,
    diameter=216,
    depth=100,
    bore_d=156,
    hub_d=40,
    shaft_d=30,
    slot_length=88.54,
    slot_width=10,
    slot_radius=88,
    blade_width=10,
    blade_twist=-180,
    blade_phase=-4,
):
    rim = s3d.extrude(name, s3d.circle(diameter), depth, both=True)
    s3d.hole(rim, bore_d)
    rim = ventilation_slots(rim, slot_length, slot_width, slot_radius, depth)
    hub = s3d.extrude("hub", s3d.circle(hub_d), depth, both=True)
    s3d.hole(hub, shaft_d)
    blades = fan_blades(hub_d, bore_d, depth, blade_width, blade_twist, blade_phase)
    return s3d.at(s3d.join(rim, hub, blades), rx=90)


def ventilation_slots(ob, length, width, radius, depth):
    tool = s3d.extrude("vent", s3d.rect(length, width), depth, both=True)
    tool = s3d.at(tool, y=radius)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(6, 0)))


def fan_blades(hub_d, bore_d, depth, width, twist, phase):
    outline = s3d.poly(
        [
            (-width / 4, hub_d / 2 - 1),
            (width / 4, hub_d / 2 - 1),
            (width / 2, bore_d / 2 + 1),
            (-width / 2, bore_d / 2 + 1),
        ]
    )
    blade = s3d.extrude("blade", outline, depth, twist=twist)
    blade = s3d.at(blade, z=-depth / 2, rz=phase - twist / 2)
    return s3d.at(blade, on=s3d.ring(4, 0))
