import math

import sand3d as s3d


def cooling_fan_alone():
    b0 = cooling_fan_body()
    return s3d.assembly("cooling_fan_alone", b0)


def cooling_fan_body():
    return s3d.group(
        "cooling_fan_body",
        s3d.transform(cooling_fan("cooling_fan"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def cooling_fan(
    name,
    diameter=22,
    height=6,
    count=9,
    blade_radius=14.27,
    section_radius=5.14,
    wall=0.75,
    sweep=29,
    phase=0,
    center_x=-0.44,
    center_y=0.21,
):
    hub = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.fillet(hub, 1, edges="top")
    blade = fan_blade(blade_radius, section_radius, wall, diameter / 2, sweep)
    blades = s3d.at(blade, on=s3d.ring(count, 0, start=phase))
    s3d.join(hub, blades)
    return s3d.transform(hub, x=center_x, y=center_y)


def fan_blade(radius, section_radius, wall, root, sweep):
    center = (radius - 3, -2.5)
    outer = section_radius + wall / 2
    inner = section_radius - wall / 2
    b = math.radians(80)
    profile = s3d.poly(
        [
            s3d.arc(center=center, r=outer, start=10, end=80),
            (center[0] + inner * math.cos(b), center[1] + inner * math.sin(b)),
            s3d.arc(center=center, r=inner, start=80, end=10),
        ]
    )
    blade = s3d.revolve("blade", profile, angle=sweep + 5)
    blade = s3d.transform(blade, x=root, y=radius, rz=265)
    core = s3d.extrude("blade_root", s3d.circle(root), wall, both=True)
    return s3d.join(core, blade)
