import math
import sand3d as s3d


def headphones():
    part_a = part_a_body()
    left = yoke_hinge(part_a, "left", x=-0.36, y=0.04, z=130.5, rx=90, ry=5.82, rz=180)
    right = yoke_hinge(
        part_a,
        "right",
        x=-0.36,
        y=0.04,
        z=130.5,
        rx=90,
        hinge_rx=180,
        hinge_rz=165.52,
        hinge_x=94.89,
        hinge_y=-14.01,
        hinge_z=-8.1,
        yoke_piece_rz=-6.42,
        yoke_piece_x=57.99,
        yoke_piece_y=24.28,
    )
    left_earcup_ = yoke_earcup(left.hinge, "left_earcup_", y=10.17, z=-8.1, rx=90)
    right_earcup_ = yoke_earcup(
        right.hinge,
        "right_earcup_",
        y=10.17,
        z=-8.1,
        ry=-90,
        rz=90,
        earcup_piece_rz=-70.12,
        earcup_piece_x=-2.6,
        earcup_piece_y=7.18,
        earcup_rz=175.24,
        earcup_x=31.04,
        earcup_y=5.48,
        yoke_piece_rz=-4.76,
        yoke_piece_x=0.27,
        yoke_piece_y=3.19,
    )
    return s3d.assembly("headphones", part_a, left, right, left_earcup_, right_earcup_)


def yoke_hinge(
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
    hinge_x=95.86,
    hinge_y=-3.31,
    hinge_z=8.1,
    hinge_rx=0,
    hinge_rz=-10.21,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    yoke = s3d.at(yoke_body(f"{stem}_yoke", x=yoke_piece_x, y=yoke_piece_y, rz=yoke_piece_rz), on=frame)
    s3d.joint(f"{stem}_yoke_spin", yoke, frame, kind="continuous")
    hinge_frame = s3d.local(yoke, hinge_x, hinge_y, hinge_z, hinge_rx, 0, hinge_rz)
    hinge = s3d.at(hinge_body(f"{stem}_hinge"), on=hinge_frame)
    s3d.joint(f"{stem}_hinge_spin", hinge, hinge_frame, kind="continuous")
    return s3d.assembly(stem, yoke, hinge, yoke=yoke, hinge=hinge)


def yoke_earcup(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    yoke_piece_x=3.18,
    yoke_piece_y=-0.35,
    yoke_piece_rz=-96.28,
    earcup_piece_x=-2.54,
    earcup_piece_y=7.21,
    earcup_piece_rz=-70.61,
    earcup_x=4.65,
    earcup_y=-31.18,
    earcup_rz=83.72,
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    yoke = s3d.at(earcup__yoke_body(f"{stem}_yoke", x=yoke_piece_x, y=yoke_piece_y, rz=yoke_piece_rz), on=frame)
    s3d.joint(f"{stem}_yoke_spin", yoke, frame, kind="continuous")
    earcup_frame = s3d.local(yoke, earcup_x, earcup_y, 75.64, 0, 90, earcup_rz)
    earcup = s3d.at(
        earcup__earcup_body(f"{stem}_earcup", x=earcup_piece_x, y=earcup_piece_y, rz=earcup_piece_rz), on=earcup_frame
    )
    s3d.joint(f"{stem}_earcup_spin", earcup, earcup_frame, kind="continuous")
    return s3d.assembly(stem, yoke, earcup, yoke=yoke, earcup=earcup)


def part_a_body():
    piece = s3d.transform(headband("headband"), x=-0.36, y=0.04, z=178.51)
    return s3d.group("part_a_body", piece)


def yoke_body(name, x=54.91, y=30.6, rz=0):
    piece = s3d.transform(headband_yoke(f"{name}_piece"), x=x, y=y, z=0, rx=-90, rz=rz)
    return s3d.group(name, piece)


def hinge_body(name):
    piece = s3d.transform(hinge_pin(f"{name}_piece"), x=0, y=0.01, z=-8.1, rx=0, ry=90, rz=90)
    return s3d.group(name, piece)


def earcup__yoke_body(name, x=3.18, y=-0.35, rz=-96.28):
    piece = s3d.transform(earcup_yoke(f"{name}_piece"), x=x, y=y, z=40.36, rx=-90, rz=rz)
    return s3d.group(name, piece)


def earcup__earcup_body(name, x=-2.54, y=7.21, rz=-70.61):
    piece = s3d.transform(earcup_housing(f"{name}_piece"), x=x, y=y, z=30.48, rx=0, ry=90, rz=rz)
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


def headband_yoke(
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
    ear = make_ear(name, ear_d, depth / 2, inner)
    ear = s3d.transform(ear, rx=-90, x=ear_x, z=ear_z)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    result = s3d.join(band, fork, ear, other)
    result = s3d.hole(result, bore_d, on=s3d.Frame((ear_x, inner, ear_z), (0, -1, 0)), depth=arm_t)
    return s3d.hole(result, bore_d, on=s3d.Frame((ear_x, -inner, ear_z), (0, 1, 0)), depth=arm_t)


def make_fork(name, x, z, length, angle, t, w):
    profile_depth = 8.1
    arm = s3d.extrude(name + "_arm", s3d.rect(profile_depth, t, r=0.635), length)
    arm = s3d.at(arm, ry=-angle, x=x, y=(w - t) / 2, z=z)
    twin = s3d.transform(s3d.copy(arm), mirror="y")
    bridge = s3d.extrude(name + "_bridge", s3d.rect(profile_depth, w), profile_depth)
    bridge = s3d.at(
        bridge, ry=-angle, x=x - length * math.sin(math.radians(angle)), z=z + length * math.cos(math.radians(angle))
    )
    return s3d.join(arm, twin, bridge)


def make_ear(name, d, outer, inner):
    ear = s3d.cone(name + "_ear", d - 1.4, outer - inner, d2=d)
    ear = s3d.fillet(ear, 0.635, edges="top bottom")
    return s3d.at(ear, z=inner)


def earcup_yoke(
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


def earcup_housing(
    name,
    d=81.39,
    h=32.48,
    neck_d=55.19,
    lip_d=57.73,
    bore_d=6.35,
    deck_z=-3.92,
    shoulder_d=80.14,
    crown_d=53.16,
    bore_z=7.64,
):
    cushion = make_cushion(d, h, deck_z)
    r = lip_d / 2
    inner = neck_d / 2
    pitch = 1.91
    groove = 0.64
    first = 5.42
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, deck_z),
                (shoulder_d / 2, deck_z),
                (shoulder_d / 2, -3.07),
                s3d.spline([(shoulder_d / 2, -3.07), (shoulder_d / 2, -1.5), (37.75, -0.55)]),
                (crown_d / 2, 0.44),
                (crown_d / 2, 2.02),
                (r, 2.02),
                (r, first),
                (inner, first),
                (inner, first + groove),
                (r, first + groove),
                (r, first + pitch),
                (inner, first + pitch),
                (inner, first + pitch + groove),
                (r, first + pitch + groove),
                (r, first + 2 * pitch),
                (inner, first + 2 * pitch),
                (inner, first + 2 * pitch + groove),
                (r, first + 2 * pitch + groove),
                (r, 13.18),
                (crown_d / 2, 13.18),
                (crown_d / 2, 14.05),
                s3d.spline([(crown_d / 2, 14.05), (crown_d / 4, 15.58), (0, h / 2)]),
                (0, deck_z),
            ]
        ),
    )
    body = drill_bosses(body, neck_d, bore_d, bore_z)
    body = crown_recesses(body, h)
    return s3d.join(body, cushion)


def make_cushion(d, h, deck_z):
    r = d / 2
    top = deck_z + 0.01
    profile = s3d.poly(
        [
            (20, top),
            (r - 2.54, top),
            s3d.spline(
                [
                    (r - 2.54, top),
                    (r - 0.3, -6.5),
                    (r - 0.3, -10),
                    (r - 2.54, -13.5),
                    (29, -h / 2 + 0.2),
                    (24, -h / 2 + 0.2),
                    (18, -14.5),
                    (15, -10),
                    (16, -6.5),
                    (20, top),
                ]
            ),
        ]
    )
    return s3d.revolve("cushion", profile)


def crown_recesses(body, h, radius=9.3, depth=3.2):
    triangle = s3d.poly([(-radius, 0), (radius / 2, radius * 0.866), (radius / 2, -radius * 0.866)])
    return s3d.pocket(body, triangle, depth=depth, on=s3d.ring(3, radius, start=90, on=s3d.Frame((0, 0, h / 2))))


def drill_bosses(body, neck_d, bore_d, bore_z, span=60.96, fillet_r=1.27):
    boss = s3d.cylinder("boss", bore_d + 2 * fillet_r, (span - neck_d) / 2 + fillet_r)
    s3d.fillet(boss, fillet_r, edges="top")
    boss = s3d.at(boss, ry=90, x=neck_d / 2 - fillet_r, z=bore_z)
    image = s3d.transform(s3d.copy(boss), mirror="x")
    s3d.join(body, boss, image)
    s3d.hole(body, bore_d, on=s3d.Frame((span / 2, 0, bore_z), normal=(1, 0, 0)), depth=span)
    return body


def hinge_pin(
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
