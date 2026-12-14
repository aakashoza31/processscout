import math

import sand3d as s3d


def impeller_alone():
    b0 = impeller_body()
    return s3d.assembly("impeller_alone", b0)


def impeller_body():
    return s3d.group(
        "impeller_body",
        s3d.transform(impeller("impeller"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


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
        radial_blades(
            diameter, hub_d, blade_count, blade_width, blade_wall, blade_rise, bottom, blade_phase
        ),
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
            s3d.spline(
                [(-rise + wall / 2, width / 2), (-rise * 0.7 + wall, 0), (wall, -width / 2)]
            ),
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
    s3d.hole(
        ob, large, depth=height - 3.5, on=s3d.ring(3, radius, on=s3d.Frame((0, 0, height / 2)))
    )
