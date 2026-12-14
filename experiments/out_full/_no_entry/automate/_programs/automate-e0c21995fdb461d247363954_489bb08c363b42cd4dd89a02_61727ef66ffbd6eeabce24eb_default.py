import math
import sand3d as s3d


def fan_casing_assembly():
    housing = housing_body()
    rotor = fan_rotor(housing, "rotor", z=2.8)
    return s3d.assembly("fan_casing_assembly", housing, rotor, rotor=rotor)


def fan_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def housing_body():
    fan_housing_piece = s3d.transform(fan_housing("fan_housing_piece"), x=0, y=0, z=5.4, rz=-8.15)
    return s3d.group("housing", fan_housing_piece)


def rotor_body(name):
    rotor_piece = s3d.transform(cooling_fan(f"{name}_piece"), x=-0.21, y=-0.44, z=4, rz=-90)
    return s3d.group(name, rotor_piece)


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


def fan_housing(
    name,
    *,
    width=40,
    height=10.8,
    bore=38,
    ear_d=8,
    pitch=32,
    floor=1.8,
    hub_d=22,
    hub_h=2.8,
    strut=2,
    screw=3.3,
    nut_d=6.4,
    nut_depth=3,
    cable_width=5.4,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(width, width, r=ear_d / 2), floor, both=True),
        z=(floor - height) / 2,
    )
    s3d.hole(base, bore)
    wall = s3d.extrude("wall", s3d.circle(width), height, both=True)
    s3d.hole(wall, bore)
    ears = s3d.at(s3d.extrude("ear", s3d.circle(ear_d), height, both=True), on=s3d.grid(2, 2, pitch, pitch))
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_h, both=True), z=(hub_h - height) / 2)
    radial_length = (bore - hub_d) / 2 + strut / 2
    rib = s3d.at(
        s3d.extrude("strut", s3d.rect(radial_length, strut), hub_h, both=True),
        x=(bore + hub_d) / 4,
        z=(hub_h - height) / 2,
    )
    ribs = s3d.at(rib, on=s3d.ring(3, 0, start=90))
    cable = s3d.at(
        s3d.extrude("cable_support", s3d.rect(radial_length, cable_width), floor, both=True),
        x=(bore + hub_d) / 4,
        z=(floor - height) / 2,
    )
    cable = s3d.transform(cable, rz=330)
    s3d.join(base, wall, ears, hub, ribs, cable)
    mounting_holes(base, screw, nut_d, nut_depth, pitch)
    return base


def mounting_holes(ob, d, nut_d, depth, pitch):
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.bbox(ob, "+Z"))
    s3d.hole(ob, d, on=frames)
    s3d.pocket(ob, s3d.polygon(6, nut_d), depth=depth, on=frames)
