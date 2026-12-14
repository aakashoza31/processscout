import math

import sand3d as s3d


def control_hub_alone():
    b0 = control_hub_body()
    return s3d.assembly("control_hub_alone", b0)


def control_hub_body():
    return s3d.group(
        "control_hub_body",
        s3d.transform(control_hub("control_hub"), x=0, y=0, z=112.12, rx=0, ry=0, rz=0),
    )


def control_hub(
    name,
    diameter=99.97,
    wall=1.37,
    bottom=-112.12,
    top=112.12,
    body_bottom=-22.48,
    body_length=76.06,
    shoulder_top=81.05,
    shoulder_d=60.06,
    bulb_d=107.49,
    bulb_z=-72.4,
    stem_d=12,
    bore_d=5,
    tube_d=7,
    tube_length=92.97,
    tube_radius=40,
    tube_z=24,
    port_d=15,
    width=120,
    port_z=9.06,
    boss_d=36,
    boss_h=16,
    blend=10,
):
    r = diameter / 2
    roof = body_bottom + body_length
    outer = [
        (r, body_bottom),
        (r, roof),
        s3d.spline([(r, roof), (r - 0.5, roof + 4), (r - 3, roof + 8)]),
        (shoulder_d / 2 + 3, shoulder_top - 2),
        s3d.spline(
            [
                (shoulder_d / 2 + 3, shoulder_top - 2),
                (shoulder_d / 2 + 1, shoulder_top - 0.5),
                (shoulder_d / 2, shoulder_top),
            ]
        ),
    ]
    envelope = s3d.revolve("envelope", s3d.poly([(0, body_bottom)] + outer + [(0, shoulder_top)]))
    body = s3d.revolve(
        name,
        s3d.poly(
            outer
            + [
                (stem_d / 2, shoulder_top),
                (stem_d / 2, shoulder_top - wall),
                (shoulder_d / 2 - wall, shoulder_top - wall),
                (r - wall, roof),
                (r - wall, body_bottom),
            ]
        ),
    )
    body = s3d.join(body, lower_vessel(bulb_d, bulb_z, bottom, stem_d, body_bottom, bore_d))
    stem = s3d.at(s3d.cylinder("stem", stem_d, top - body_bottom), z=body_bottom)
    boss = s3d.at(s3d.extrude("boss", s3d.polygon(6, boss_d), boss_h), z=shoulder_top)
    body = s3d.join(body, stem, boss, top_blend(stem_d, blend, shoulder_top + boss_h))
    riser = s3d.at(
        s3d.cylinder("riser", tube_d, tube_length), x=tube_radius, z=tube_z - tube_length / 2
    )
    s3d.hole(riser, bore_d, on=(tube_radius, 0))
    riser = s3d.intersect(riser, envelope)
    body = s3d.join(body, s3d.at(riser, on=s3d.ring(20, 0)))
    body = radial_ports(body, width, port_d, bore_d, port_z, r)
    s3d.hole(body, bore_d, on=s3d.ring(4, width / 2).move(z=port_z).turn(ry=90))
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, bore_d, on=s3d.ring(20, tube_radius).move(z=shoulder_top), depth=body_length)
    return body


def top_blend(d, r, z):
    return s3d.revolve(
        "top_blend",
        s3d.poly(
            [
                (0, z),
                (d / 2 + r, z),
                s3d.arc(center=(d / 2 + r, z + r), r=r, start=270, end=180),
                (0, z + r),
            ]
        ),
    )


def radial_ports(ob, width, d, bore, z, r):
    port = s3d.revolve(
        "port",
        s3d.poly(
            [
                (bore / 2, 0),
                (d / 2, 0),
                (d / 2, r),
                (d / 2 + 2, r + 2),
                (d / 2, r + 5),
                (d / 2, width / 2 - 2),
                (d / 2 - 2, width / 2),
                (bore / 2, width / 2),
            ]
        ),
    )
    return s3d.join(ob, s3d.at(port, on=s3d.ring(4, 0).move(z=z).turn(ry=90)))


def lower_vessel(d, z, bottom, stem_d, body_bottom, bore_d):
    radius = d / 2
    inner = 97.02 / 2
    outer_bottom = math.sqrt(radius**2 - (bottom - z) ** 2)
    outline = s3d.poly(
        [
            (outer_bottom, bottom),
            s3d.arc(
                center=(0, z), r=radius, start=math.degrees(math.asin((bottom - z) / radius)), end=0
            ),
            (radius, z + 3),
            s3d.spline([(radius, z + 3), (radius - 0.5, z + 8), (49.35, -57.57)]),
            (10.395, -31.19),
            s3d.spline([(10.395, -31.19), (stem_d / 2, -27), (stem_d / 2, body_bottom)]),
            (bore_d / 2, body_bottom),
            (bore_d / 2, -32),
            (40, -57),
            s3d.spline([(40, -57), (46, -65), (inner, z)]),
            s3d.arc(
                center=(0, z), r=inner, start=0, end=math.degrees(math.asin((bottom - z) / inner))
            ),
            (outer_bottom, bottom),
        ]
    )
    return s3d.revolve("lower_vessel", outline)
