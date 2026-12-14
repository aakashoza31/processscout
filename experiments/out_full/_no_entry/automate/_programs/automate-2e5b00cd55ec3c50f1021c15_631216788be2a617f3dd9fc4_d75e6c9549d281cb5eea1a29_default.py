import math
import sand3d as s3d


def radial_handle_control():
    part_a = part_a_body()
    upper_handle_carriage = handlebar(part_a, "upper_handle_carriage", x=1.22, y=-0.03, z=122.12, rx=90, ry=43.97)
    side_handle_carriage = handlebar(part_a, "side_handle_carriage", x=0.04, y=11.88, z=120.18, ry=-90)
    top_handle_carriage = control_handle(part_a, "top_handle_carriage", x=1.22, y=11.88, z=222.21)
    return s3d.assembly(
        "radial_handle_control", part_a, upper_handle_carriage, side_handle_carriage, top_handle_carriage
    )


def handlebar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    stem = name
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(handle_carriage_body(f"{stem}"), on=frame)
    slide_frame = s3d.local(parent, x, y, z, rx, ry, rz)
    s3d.joint(f"{stem}_slide", carriage, slide_frame, kind="prismatic", range=(-40, 40))
    spin_frame = s3d.local(parent, x, y, z, rx, ry, rz)
    s3d.joint(f"{stem}_spin", carriage, spin_frame, kind="continuous")
    return carriage


def control_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    stem = name
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(top_handle_carriage_body(f"{stem}"), on=frame)
    slide_frame = s3d.local(parent, x, y, z, rx, ry, rz)
    s3d.joint(f"{stem}_slide", carriage, slide_frame, kind="prismatic", range=(-152.7, 0))
    spin_frame = s3d.local(parent, x, y, z, rx, ry, rz)
    s3d.joint(f"{stem}_spin", carriage, spin_frame, kind="continuous")
    return carriage


def part_a_body():
    hub = s3d.transform(control_hub("control_hub"), x=1.22, y=11.88, z=112.09, rz=-90)
    grip_1 = s3d.transform(octagonal_grip("octagonal_grip_1"), x=210.04, y=11.88, z=120.18, rx=90, ry=-6.05, rz=90)
    grip_3 = s3d.transform(octagonal_grip("octagonal_grip_3"), x=1.22, y=-210.03, z=122.12, rx=-90, ry=43.97)
    grip_4 = s3d.transform(octagonal_grip("octagonal_grip_4"), x=-209.96, y=11.88, z=120.18, rx=90, ry=6.05, rz=-90)
    grip_5 = s3d.transform(octagonal_grip("octagonal_grip_5"), x=1.23, y=209.97, z=122.12, rx=90, ry=43.97)
    return s3d.group("part_a_body", hub, grip_1, grip_3, grip_4, grip_5)


def handle_carriage_body(name):
    rod_1 = s3d.transform(handle_rod(f"{name}_handle_rod_1"), z=-95)
    rod_2 = s3d.transform(handle_rod(f"{name}_handle_rod_2"), z=95)
    return s3d.group(name, rod_1, rod_2)


def top_handle_carriage_body(name):
    grip = s3d.transform(octagonal_grip(f"{name}_octagonal_grip"), z=140.43, rz=44.29)
    rod = s3d.transform(handle_rod(f"{name}_handle_rod"), z=25.43)
    return s3d.group(name, grip, rod)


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
    riser = s3d.at(s3d.cylinder("riser", tube_d, tube_length), x=tube_radius, z=tube_z - tube_length / 2)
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
        s3d.poly([(0, z), (d / 2 + r, z), s3d.arc(center=(d / 2 + r, z + r), r=r, start=270, end=180), (0, z + r)]),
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
            s3d.arc(center=(0, z), r=radius, start=math.degrees(math.asin((bottom - z) / radius)), end=0),
            (radius, z + 3),
            s3d.spline([(radius, z + 3), (radius - 0.5, z + 8), (49.35, -57.57)]),
            (10.395, -31.19),
            s3d.spline([(10.395, -31.19), (stem_d / 2, -27), (stem_d / 2, body_bottom)]),
            (bore_d / 2, body_bottom),
            (bore_d / 2, -32),
            (40, -57),
            s3d.spline([(40, -57), (46, -65), (inner, z)]),
            s3d.arc(center=(0, z), r=inner, start=0, end=math.degrees(math.asin((bottom - z) / inner))),
            (outer_bottom, bottom),
        ]
    )
    return s3d.revolve("lower_vessel", outline)


def handle_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 190.0, both=True))


def octagonal_grip(name, width=30, depth=30, height=40):
    radius = width / 2
    return s3d.extrude(name, s3d.polygon(8, 2 * radius), height, both=True)
