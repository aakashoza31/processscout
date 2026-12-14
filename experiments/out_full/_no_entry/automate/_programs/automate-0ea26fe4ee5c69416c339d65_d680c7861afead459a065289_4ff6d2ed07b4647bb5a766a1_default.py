import math
import sand3d as s3d


def eyeglasses():
    temple_carrier = temple_carrier_body()
    eyeglass_front = front(temple_carrier, "eyeglass_front", x=-61.81, y=11.12, z=8.11, rx=90, ry=70)
    opposite_temple = temple(eyeglass_front, "opposite_temple", x=45.87, y=126.03, rz=145)
    return s3d.assembly("eyeglasses", temple_carrier, eyeglass_front, opposite_temple)


def front(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    eyeglass_front = s3d.at(eyeglass_front_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", eyeglass_front, frame, kind="continuous")
    return eyeglass_front


def temple(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    opposite_temple = s3d.at(opposite_temple_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", opposite_temple, frame, kind="continuous")
    return opposite_temple


def temple_carrier_body():
    temple_arm_piece = s3d.transform(temple_arm("temple_arm"), x=-84, y=5.97, z=66.89, ry=70)
    return s3d.group("temple_carrier", temple_arm_piece)


def eyeglass_front_body(name):
    piece = s3d.transform(part_c(f"{name}_piece"), x=25.76, y=61.99, z=11.07, rx=-90, rz=70)
    return s3d.group(name, piece)


def opposite_temple_body(name):
    piece = s3d.transform(opposite_temple_arm(f"{name}_piece"), x=62.83, y=-0.75, z=5.15, rx=-90)
    return s3d.group(name, piece)


def temple_arm(
    name,
    length=130.16,
    width=29.51,
    thick=5.92,
    outer_r=30,
    inner_r=20,
    bend_x=-27.08,
    outer_y=-19.36,
    inner_y=-14.85,
    arm_t=2.6,
    hinge_d=4.4,
    hinge_pitch=6.8,
    bore_d=1,
    bend_angle=140,
    tip_length=9,
    edge_r=1,
):
    tangent = (
        bend_x + inner_r * math.cos(math.radians(bend_angle)),
        inner_y + inner_r * math.sin(math.radians(bend_angle)),
    )
    outline = s3d.poly(
        [
            (-length / 2, -width / 2 + edge_r),
            (-length / 2 + edge_r, -width / 2),
            (-length / 2 + tip_length, -width / 2),
            tangent,
            s3d.arc(center=(bend_x, inner_y), r=inner_r, start=bend_angle, end=90),
            (length / 2, inner_y + inner_r),
            (length / 2, width / 2),
            (bend_x, outer_y + outer_r),
            s3d.arc(center=(bend_x, outer_y), r=outer_r, start=90, end=bend_angle),
        ]
    )
    arm = s3d.extrude(name, outline, arm_t, both=True)
    arm = s3d.fillet(arm, edge_r, edges="top bottom")
    arm = s3d.at(arm, z=-thick / 2 + arm_t / 2)
    return add_hinge(arm, length / 2 - hinge_d / 2, width / 2, thick, hinge_d, hinge_pitch, bore_d, edge_r)


def add_hinge(arm, x, y, thick, d, pitch, bore, t):
    ear = s3d.extrude(
        "ear",
        s3d.poly(
            [(-d * 2, -thick / 2), (d / 2, -thick / 2), (d / 2, 0), s3d.arc(center=(0, 0), r=d / 2, start=0, end=130)]
        ),
        t,
    )
    ear = s3d.hole(ear, bore, on=ear.face("top"))
    ear = s3d.at(ear, rx=90)
    ears = s3d.at(ear, on=s3d.grid(1, 2, 0, pitch), x=x, y=y - pitch / 2, z=thick / 2 - d / 2)
    return s3d.join(arm, ears)


def opposite_temple_arm(
    name, length=130.16, width=29.51, thickness=5.92, skin=2.6, edge_r=1, hinge_d=4.4, bore_d=1.75, pitch=6.8
):
    half = length / 2
    bottom = -thickness / 2
    outline = s3d.poly(
        [
            (-half, width / 2),
            (27.08, 10.64),
            s3d.spline([(27.08, 10.64), (36, 9), (43, 5), (55.16, -5.47)], tangents=((1, 0), (0.75, -0.66))),
            (half, -12.5),
            (half, -14),
            (61.34, -14.33),
            (40.3, 0.2),
            s3d.spline([(40.3, 0.2), (34, 3.9), (27.08, 5.15)], tangents=((-0.75, 0.66), (-1, 0))),
            (-half, 5.15),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, skin), z=bottom)
    s3d.fillet(body, edge_r, edges="top bottom")
    return hinge_ears(body, half, bottom, skin, hinge_d, bore_d, pitch)


def hinge_ears(body, half, bottom, skin, hinge_d, bore_d, pitch):
    x = -half + hinge_d / 2
    z = 0.75
    profile = s3d.poly(
        [
            (x - hinge_d / 2, bottom),
            (x + 5.72, bottom),
            (x + 5.72, bottom + skin),
            (x + hinge_d / 2, z),
            s3d.arc(center=(x, z), r=hinge_d / 2, start=0, end=180),
        ]
    )
    ear = s3d.extrude("hinge", profile, 2.3)
    ear = s3d.at(ear, rx=90, y=7.45)
    other = s3d.transform(s3d.copy(ear), y=pitch)
    s3d.join(body, ear, other)
    s3d.hole(body, bore_d, on=s3d.Frame((x, 16, z), normal=(0, -1, 0)))
    return body


def part_c(
    name,
    width=141.93,
    depth=48.96,
    thick=10.21,
    rim_t=3,
    rim_w=2.3,
    seat=1,
    hinge_d=3.96,
    hinge_l=4,
    hinge_y=15.47,
    bore_d=1.75,
):
    lens = lens_outline(width, depth)
    rim = s3d.at(s3d.extrude(name, s3d.offset(lens, rim_w), seat), z=-thick / 2)
    s3d.pocket(rim, lens)
    wall = s3d.at(s3d.extrude("rim wall", s3d.offset(lens, rim_w), rim_t - seat), z=-thick / 2 + seat)
    s3d.pocket(wall, s3d.offset(lens, rim_w / 2))
    s3d.join(rim, wall)
    twin = s3d.transform(s3d.copy(rim), mirror="x")
    bridge = s3d.at(
        s3d.extrude(
            "bridge",
            s3d.spline(
                [
                    (-width * 0.10, depth * 0.35),
                    (-width * 0.07, depth * 0.38),
                    (0, depth * 0.42),
                    (width * 0.07, depth * 0.38),
                    (width * 0.10, depth * 0.35),
                    (width * 0.065, depth * 0.21),
                    (0, depth * 0.30),
                    (-width * 0.065, depth * 0.21),
                ],
                closed=True,
            ),
            rim_t,
        ),
        z=-thick / 2,
    )
    s3d.join(rim, twin, bridge)
    pad = s3d.loft(
        "nose pad",
        s3d.station(-thick / 2 + seat, 4, depth * 0.28, x=width * 0.06, y=depth * 0.16),
        s3d.station(thick * 0.25, 3, depth * 0.20, x=width * 0.045, y=depth * 0.16),
    )
    s3d.join(rim, pad, s3d.transform(s3d.copy(pad), mirror="x"))
    add_hinges(rim, width, thick, hinge_d, hinge_l, hinge_y, bore_d, seat)
    return rim


def lens_outline(w, d):
    return s3d.spline(
        [
            (w * 0.067, d * 0.28),
            (w * 0.16, d * 0.41),
            (w * 0.28, d * 0.44),
            (w * 0.40, d * 0.38),
            (w * 0.445, d * 0.25),
            (w * 0.435, -d * 0.08),
            (w * 0.395, -d * 0.36),
            (w * 0.33, -d * 0.43),
            (w * 0.21, -d * 0.42),
            (w * 0.13, -d * 0.32),
            (w * 0.085, -d * 0.06),
        ],
        closed=True,
    )


def add_hinges(ob, w, h, d, l, y, bore, t):
    frame = s3d.grid(2, 1, w - 2 * d).move(y=y, z=h / 2 - d / 2)
    barrel = s3d.at(s3d.extrude("hinge", s3d.circle(d), l, both=True), on=frame, rx=90)
    support = s3d.at(s3d.box("hinge upright", d, l, h - d / 2), on=s3d.grid(2, 1, w - 2 * d).move(y=y, z=-h / 2))
    feet = s3d.at(s3d.box("hinge foot", 2 * d, l, t), on=s3d.grid(2, 1, w - 2 * d).move(y=y, z=-h / 2))
    s3d.join(ob, barrel, support, feet)
    s3d.hole(ob, bore, on=frame.turn(rx=90))
