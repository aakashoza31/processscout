import math
import sand3d as s3d


def centrifugal_blower():
    casing = casing_body()
    rotor = spinning_rotor(casing, "rotor", x=0.04, z=77.06)
    return s3d.assembly("centrifugal_blower", casing, rotor, rotor=rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def casing_body():
    casing = blower_casing("casing_blower_casing")
    shaft = drive_shaft("casing_drive_shaft")
    casing = s3d.transform(casing, x=0.04, y=0, z=37.69, rz=180)
    shaft = s3d.transform(shaft, x=0.04, y=0, z=47.06)
    return s3d.group("casing", casing, shaft)


def rotor_body(name):
    piece = impeller(f"{name}_piece")
    piece = s3d.transform(piece, z=-7.5)
    return s3d.group(name, piece)


def blower_casing(
    name,
    d=66,
    inner=61,
    h=74.65,
    straight=56.95,
    bottom_d=40.53,
    hub_d=23.6,
    core_d=10,
    hub_top=-5.63,
    web_t=4,
    hole_d=5.2,
    pilot_d=3.2,
    port_d=12,
    rim_r=1,
):
    low = -h / 2
    shoulder = h / 2 - rim_r - straight
    rim = h / 2
    wall = (d - inner) / 2
    casing = s3d.revolve(
        name,
        s3d.poly(
            [
                (bottom_d / 2, low),
                (d / 2, shoulder),
                (d / 2, rim),
                (inner / 2, rim),
                (inner / 2, shoulder),
                (bottom_d / 2 - wall, low),
            ]
        ),
    )
    hub_base = hub_top - (hub_d - core_d) / 2 / math.tan(math.radians(24.39))
    hub = s3d.revolve(
        "hub",
        s3d.poly(
            [
                (0, low),
                (core_d / 2, low),
                (core_d / 2, hub_base),
                (hub_d / 2, hub_top),
                (0, hub_top),
            ]
        ),
    )
    casing = s3d.join(casing, hub)
    casing = support_webs(casing, core_d / 2, bottom_d / 2, d / 2, low, shoulder, hub_top - web_t / 2, web_t)
    casing = hub_holes(casing, hole_d, pilot_d, hub_top, 7.9, 12.36, web_t / 2)
    casing = side_port(casing, port_d, d / 2, 0.37, wall * 2)
    return casing


def support_webs(ob, core_r, bottom_r, outer_r, low, shoulder, top, thickness):
    profile = s3d.poly([(core_r, low), (bottom_r, low), (outer_r, shoulder), (outer_r, top), (core_r, top)])
    web = s3d.extrude("support", profile, thickness, both=True)
    web = s3d.at(web, rx=90)
    frames = s3d.ring(4, 0, start=-9.35)
    ob = s3d.join(ob, s3d.at(web, on=frames))
    rod = s3d.extrude("rounded_support", s3d.circle(thickness), outer_r - core_r)
    rod = s3d.at(rod, ry=90, x=core_r, z=top)
    return s3d.join(ob, s3d.at(rod, on=frames))


def hub_holes(ob, diameter, pilot, top, radius, depth, ledge):
    ob = s3d.hole(
        ob,
        pilot,
        depth=depth + ledge,
        on=s3d.ring(4, radius, start=30.5, on=s3d.Frame((0, 0, top))),
    )
    return s3d.hole(
        ob,
        diameter,
        depth=depth,
        on=s3d.ring(4, radius, start=30.5, on=s3d.Frame((0, 0, top - ledge))),
    )


def side_port(ob, diameter, radius, height, depth):
    frame = s3d.ring(1, radius, start=-99.35, on=s3d.Frame((0, 0, height)))[0]
    frame = frame.turn(ry=90)
    return s3d.hole(ob, diameter, on=frame, depth=depth)


def impeller(
    name,
    diameter=60,
    thickness=15.01,
    blade_count=18,
    hub_d=26,
    nose_d=7.87,
    bore_d=8.5,
    bolt_d=3,
    counter_d=5,
    bolt_radius=6.35,
    blade_width=5,
    blade_wall=0.9,
    blade_rise=4.5,
    blade_phase=-5,
):
    bottom = -thickness / 2
    boss = hub(name, hub_d, nose_d, thickness)
    s3d.join(
        boss,
        radial_blades(diameter, hub_d, blade_count, blade_width, blade_wall, blade_rise, bottom, blade_phase),
    )
    s3d.hole(boss, bore_d, depth=2, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))
    s3d.cut(boss, s3d.at(s3d.cone("drill_point", bore_d, bore_d / 2), z=bottom + 2))
    bolt_holes(boss, bolt_d, counter_d, bolt_radius, bottom, thickness)
    return boss


def hub(name, diameter, nose, height):
    low = -height / 2
    shoulder = height / 2 - 2
    outline = s3d.poly(
        [
            (0, low),
            (diameter / 2, low),
            (nose / 2, shoulder),
            s3d.spline(
                [(nose / 2, shoulder), (nose / 4, height / 2 - 0.5), (0, height / 2)],
                tangents=((-1, 1), (-1, 0)),
            ),
            (0, low),
        ]
    )
    return s3d.revolve(name, outline)


def radial_blades(diameter, hub_d, count, width, wall, rise, bottom, phase):
    section = s3d.poly(
        [
            (0, -width / 2),
            s3d.spline([(0, -width / 2), (-rise * 0.7, 0), (-rise, width / 2)]),
            (-rise + wall / 2, width / 2),
            s3d.spline([(-rise + wall / 2, width / 2), (-rise * 0.7 + wall, 0), (wall, -width / 2)]),
            (0, -width / 2),
        ]
    )
    blade = s3d.extrude("blade", section, (diameter - hub_d) / 2 + 2)
    blade = s3d.at(blade, ry=90, x=hub_d / 2 - 2, z=bottom + wall)
    return s3d.at(blade, on=s3d.ring(count, 0, start=phase))


def bolt_holes(ob, small, large, radius, bottom, height):
    s3d.hole(
        ob,
        small,
        depth=3.5,
        on=s3d.ring(3, radius, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1))),
    )
    s3d.hole(ob, large, depth=height - 3.5, on=s3d.ring(3, radius, on=s3d.Frame((0, 0, height / 2))))


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(28.0), 30.0, both=True))
