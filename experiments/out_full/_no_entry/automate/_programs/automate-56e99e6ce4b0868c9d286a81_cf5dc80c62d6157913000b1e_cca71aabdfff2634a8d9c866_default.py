import math
import sand3d as s3d


def headphones():
    part_a = part_a_body()
    left = earcup_hanger(part_a, "left", x=-0.36, y=0.04, z=130.5, rx=90, ry=5.82, rz=180)
    right = earcup_hanger(
        part_a,
        "right",
        x=-0.36,
        y=0.04,
        z=130.5,
        rx=90,
        pivot_rx=180,
        pivot_rz=165.52,
        pivot_x=94.89,
        pivot_y=-14.01,
        pivot_z=-8.1,
        yoke_piece_rz=-6.42,
        yoke_piece_x=57.99,
        yoke_piece_y=24.28,
    )
    left_earcup = earcup_unit(left.pivot, "left_earcup", y=10.17, z=-8.1, rx=90)
    right_earcup = earcup_unit(
        right.pivot,
        "right_earcup",
        y=10.17,
        z=-8.1,
        ry=-90,
        rz=90,
        cup_piece_rz=-70.12,
        cup_piece_x=-2.6,
        cup_piece_y=7.18,
        cup_rz=175.24,
        cup_x=31.04,
        cup_y=5.48,
        mount_piece_rz=-4.76,
        mount_piece_x=0.27,
        mount_piece_y=3.19,
    )
    return s3d.assembly("headphones", part_a, left, right, left_earcup, right_earcup)


def earcup_hanger(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    yoke_piece_x=54.91,
    yoke_piece_y=30.6,
    yoke_piece_rz=0,
    pivot_x=95.86,
    pivot_y=-3.31,
    pivot_z=8.1,
    pivot_rx=0,
    pivot_rz=-10.21,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    yoke = s3d.at(yoke_body(f"{stem}_yoke", x=yoke_piece_x, y=yoke_piece_y, rz=yoke_piece_rz), on=frame)
    s3d.joint(f"{stem}_yoke_spin", yoke, frame, kind="continuous")
    pivot_frame = s3d.local(yoke, pivot_x, pivot_y, pivot_z, pivot_rx, 0, pivot_rz)
    pivot = s3d.at(pivot_body(f"{stem}_pivot"), on=pivot_frame)
    s3d.joint(f"{stem}_pivot_spin", pivot, pivot_frame, kind="continuous")
    return s3d.assembly(stem, yoke, pivot, yoke=yoke, pivot=pivot)


def earcup_unit(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    mount_piece_x=3.18,
    mount_piece_y=-0.35,
    mount_piece_rz=-96.28,
    cup_piece_x=-2.54,
    cup_piece_y=7.21,
    cup_piece_rz=-70.61,
    cup_x=4.65,
    cup_y=-31.18,
    cup_rz=83.72,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mount = s3d.at(earcup_mount_body(f"{stem}_mount", x=mount_piece_x, y=mount_piece_y, rz=mount_piece_rz), on=frame)
    s3d.joint(f"{stem}_mount_spin", mount, frame, kind="continuous")
    cup_frame = s3d.local(mount, cup_x, cup_y, 75.64, 0, 90, cup_rz)
    cup = s3d.at(earcup_cup_body(f"{stem}_cup", x=cup_piece_x, y=cup_piece_y, rz=cup_piece_rz), on=cup_frame)
    s3d.joint(f"{stem}_cup_spin", cup, cup_frame, kind="continuous")
    return s3d.assembly(stem, mount, cup, mount=mount, cup=cup)


def part_a_body():
    piece = headband("headband_piece")
    piece = s3d.transform(piece, x=-0.36, y=0.04, z=178.51)
    return s3d.group("part_a_body", piece)


def yoke_body(name, x=54.91, y=30.6, rz=0):
    piece = earcup_yoke(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, rx=-90, rz=rz)
    return s3d.group(name, piece)


def pivot_body(name):
    piece = swivel_hub(f"{name}_piece")
    piece = s3d.transform(piece, y=0.01, z=-8.1, ry=90, rz=90)
    return s3d.group(name, piece)


def earcup_mount_body(name, x=3.18, y=-0.35, rz=-96.28):
    piece = earcup_mount(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=40.36, rx=-90, rz=rz)
    return s3d.group(name, piece)


def earcup_cup_body(name, x=-2.54, y=7.21, rz=-70.61):
    piece = earcup(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=30.48, ry=90, rz=rz)
    return s3d.group(name, piece)


def headband(
    name,
    width=33.45,
    inner_d=152.4,
    outer_d=175.54,
    channel_inner=159.7,
    channel_outer=164.15,
    channel_width=25.4,
    arc_angle=140,
    axis_z=-48.01,
):
    band = s3d.revolve(
        name,
        [(inner_d / 2, -width / 2), (outer_d / 2, -width / 2), (outer_d / 2, width / 2), (inner_d / 2, width / 2)],
        angle=arc_angle,
    )
    groove = s3d.revolve(
        "channel",
        [
            (channel_inner / 2, -channel_width / 2),
            (channel_outer / 2, -channel_width / 2),
            (channel_outer / 2, channel_width / 2),
            (channel_inner / 2, channel_width / 2),
        ],
        angle=arc_angle,
    )
    band = s3d.cut(band, groove)
    band = s3d.at(band, rz=(180 - arc_angle) / 2)
    return s3d.transform(band, rx=90, z=axis_z)


def earcup_yoke(
    name,
    width=109.96,
    depth=39,
    height=103.07,
    outer_d=164.15,
    inner_d=159.7,
    band_width=25.4,
    ear_d=12.6,
    bore_d=6.35,
    arm_t=4.76,
    fork_length=25.5,
    fork_angle=31.3,
):
    cx = -width / 2 + 0.07
    cz = height / 2 - outer_d / 2 - 0.055
    ear_x = 40.95
    ear_z = -33.92
    start_angle = 17
    inset = 0.18
    band = s3d.revolve(
        name,
        [
            (inner_d / 2 - inset, -band_width / 2),
            (outer_d / 2 - inset, -band_width / 2),
            (outer_d / 2 - inset, band_width / 2),
            (inner_d / 2 - inset, band_width / 2),
        ],
        angle=90 - start_angle,
    )
    band = s3d.at(band, rz=start_angle)
    band = s3d.transform(band, rx=90, x=cx, z=cz)
    fork = make_fork(name, ear_x, ear_z, fork_length, fork_angle, arm_t, band_width)
    inner = band_width / 2 - arm_t
    ear = s3d.transform(make_ear(name, ear_d, depth / 2, inner), rx=-90, x=ear_x, z=ear_z)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    result = s3d.join(band, fork, ear, other)
    result = s3d.hole(result, bore_d, on=s3d.Frame((ear_x, inner, ear_z), (0, -1, 0)), depth=arm_t)
    return s3d.hole(result, bore_d, on=s3d.Frame((ear_x, -inner, ear_z), (0, 1, 0)), depth=arm_t)


def make_fork(name, x, z, length, angle, t, w):
    pd = 8.1
    arm = s3d.extrude(name + "_arm", s3d.rect(pd, t, r=0.635), length)
    arm = s3d.at(arm, ry=-angle, x=x, y=(w - t) / 2, z=z)
    twin = s3d.transform(s3d.copy(arm), mirror="y")
    bridge = s3d.extrude(name + "_bridge", s3d.rect(pd, w), pd)
    bridge = s3d.at(
        bridge, ry=-angle, x=x - length * math.sin(math.radians(angle)), z=z + length * math.cos(math.radians(angle))
    )
    return s3d.join(arm, twin, bridge)


def make_ear(name, d, outer, inner):
    ear = s3d.cone(name + "_ear", d - 1.4, outer - inner, d2=d)
    ear = s3d.fillet(ear, 0.635, edges="top bottom")
    return s3d.at(ear, z=inner)


def earcup_mount(
    name,
    w=77.22,
    d=80.72,
    inner_d=60.96,
    band_h=8.13,
    lip=0.79,
    end_d=10.16,
    handle_d=11.68,
    handle_l=33.01,
    cy=-35.28,
    base_z=0.77,
    handle_z=-3.2,
    neck_y=9.88,
    pin_d=6.35,
    pin_pitch=60.33,
    blend=1.27,
):
    ri = inner_d / 2
    ro = w / 2
    profile = [
        (ri, base_z),
        (ro, base_z),
        (ro, base_z + lip),
        (ro - lip * 2, base_z + lip * 3),
        (ri + lip * 3, base_z + band_h - lip),
        (ri, base_z + band_h),
    ]
    band = s3d.at(s3d.revolve(name, profile, angle=180), y=cy)
    ends = rounded_ends(profile, ri, ro, cy, end_d, base_z + band_h - end_d / 2)
    handle = s3d.at(s3d.cylinder("handle", handle_d, handle_l), y=d / 2, z=handle_z, rx=90)
    neck = neck_transition(handle_d, cy + ri, neck_y, base_z, base_z + band_h, handle_z, blend, lip)
    pin = s3d.at(s3d.sphere("pivot", pin_d), x=pin_pitch / 2, y=cy, z=base_z + band_h / 2 - pin_d / 2)
    twin = s3d.transform(s3d.copy(pin), mirror="x")
    return s3d.join(band, ends, handle, neck, pin, twin)


def rounded_ends(profile, ri, ro, cy, diameter, height):
    ring_body = s3d.at(s3d.revolve("end", profile), y=cy)
    cap_tool = s3d.at(
        s3d.extrude("end_round", s3d.circle(diameter), ro - ri, both=True), x=(ro + ri) / 2, y=cy, z=height, ry=90
    )
    cap = s3d.intersect(ring_body, cap_tool)
    return s3d.join(cap, s3d.transform(s3d.copy(cap), mirror="x"))


def neck_transition(width, start, end, bottom, top, handle_z, blend, lip):
    low = handle_z - width / 2
    high = handle_z + width / 2
    ramp = end - width / 2 - lip
    outline = s3d.poly(
        [
            (start, bottom),
            (start, top),
            (blend, top - lip),
            (end - blend, high),
            (end + width / 2, high),
            (end + width / 2, low),
            (ramp + bottom - low, low),
            (ramp, bottom),
        ],
        fillet=blend,
    )
    neck = s3d.extrude("neck", outline, width, both=True)
    neck = s3d.fillet(neck, blend, edges="top bottom")
    return s3d.at(neck, rx=90, rz=90)


def earcup(
    name,
    width=81.36,
    height=32.48,
    housing_d=57.73,
    neck_d=53.14,
    cushion_inner=40.23,
    seat_z=-3.92,
    shoulder_z=2.02,
    cap_z=13.0,
    bore_d=6.35,
    bore_z=7.64,
    sphere_d=270.77,
):
    r = width / 2
    bottom = -height / 2
    base = s3d.revolve(name, cushion_profile(r, cushion_inner / 2, bottom, seat_z))
    sphere_r = sphere_d / 2
    sphere_center = height / 2 - sphere_r
    crown_start = math.degrees(math.acos(neck_d / sphere_d))
    crown_edge = sphere_center + math.sqrt(sphere_r**2 - (neck_d / 2) ** 2)
    housing = s3d.revolve(
        "housing",
        s3d.poly(
            [
                (0, seat_z),
                (r - 0.63, seat_z),
                (r - 0.63, seat_z + 0.85),
                (neck_d / 2, 0.44),
                (neck_d / 2, shoulder_z),
                (housing_d / 2, shoulder_z),
                (housing_d / 2, cap_z),
                (neck_d / 2, cap_z),
                (neck_d / 2, crown_edge),
                s3d.arc(center=(0, sphere_center), r=sphere_r, start=crown_start, end=90),
                (0, seat_z),
            ]
        ),
    )
    base = s3d.join(base, housing)
    cross_bore(base, bore_d, bore_z)
    crown_recesses(base, neck_d, cap_z + 0.55, height)
    return base


def cushion_profile(r, inner, bottom, seat):
    return s3d.poly(
        [
            (0, seat),
            (inner, seat),
            s3d.spline(
                [
                    (inner, seat),
                    (inner - 4.5, seat - 3),
                    (inner - 5.3, bottom + 6),
                    (inner - 3, bottom + 2.5),
                    (inner + 4, bottom),
                ],
                tangents=((-1, -0.5), (1, 0)),
            ),
            (r - 6, bottom),
            s3d.spline(
                [
                    (r - 6, bottom),
                    (r - 1, bottom + 2.5),
                    (r, bottom + 6),
                    (r - 0.6, bottom + 9),
                    (r - 0.4, seat - 1),
                    (r - 2, seat + 3),
                    (r - 6, seat + 3.8),
                ],
                tangents=((1, 0), (-1, 0)),
            ),
            (0, seat + 3.8),
        ]
    )


def cross_bore(ob, diameter, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, z), normal=(1, 0, 0)))


def crown_recesses(ob, diameter, floor, height):
    radius = diameter / 6
    tool = s3d.extrude("triangular recess", s3d.polygon(3, radius * 2), height / 2 - floor + 1)
    tool = s3d.at(tool, on=s3d.ring(3, radius, start=90), z=floor, rz=180)
    return s3d.cut(ob, tool)


def swivel_hub(
    name,
    body_d=14.29,
    height=25.4,
    shaft_d=11.43,
    shaft_l=3.41,
    pin_d=6.35,
    pin_l=6.35,
    bore_d=12.19,
    bore_depth=22.86,
    pitch=22.56,
    rim_r=1.27,
    bevel=0.635,
):
    hub = s3d.at(s3d.cylinder(name, body_d, height), z=-height / 2)
    s3d.fillet(hub, rim_r, edges="top")
    s3d.chamfer(hub, bevel, edges="bottom")
    add_trunnions(hub, shaft_d, shaft_l, pin_d, pin_l, pitch)
    blind_bore(hub, bore_d, bore_depth)
    return hub


def add_trunnions(hub, shaft_d, shaft_l, pin_d, pin_l, pitch):
    shoulder = (pitch - pin_l) / 2
    boss = s3d.at(s3d.cylinder("boss", shaft_d, shaft_l), ry=90, x=shoulder - shaft_l)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_l), ry=90, x=shoulder)
    half = s3d.join(boss, pin)
    other = s3d.transform(s3d.copy(half), mirror="x")
    s3d.join(hub, half, other)


def blind_bore(hub, diameter, depth):
    s3d.hole(hub, diameter, depth=depth, on=s3d.bbox(hub, "-Z"))
