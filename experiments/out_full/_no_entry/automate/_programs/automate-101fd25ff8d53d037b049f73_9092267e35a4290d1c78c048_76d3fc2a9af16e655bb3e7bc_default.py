import math
import sand3d as s3d


def eyeglasses():
    right_temple = right_temple_body()
    eyewear_front = eyeglass_front(right_temple, "eyewear_front", x=-65.79, y=2.82, z=15.72, rx=90, ry=70)
    left_temple = temple_arm(eyewear_front, "left_temple", x=48.6, y=133.52, rz=145)
    return s3d.assembly("eyeglasses", right_temple, eyewear_front, left_temple)


def eyeglass_front(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    eyewear_front = s3d.at(eyewear_front_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", eyewear_front, frame, kind="continuous")
    return eyewear_front


def temple_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_temple = s3d.at(left_temple_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_temple, frame, kind="continuous")
    return left_temple


def right_temple_body():
    piece = right_temple_arm("right_temple_arm")
    piece = s3d.transform(piece, x=-87.98, y=-2.33, z=74.5, ry=70)
    return s3d.group("right_temple", piece)


def eyewear_front_body(name):
    piece = spectacle_front(f"{name}_piece")
    piece = s3d.transform(piece, x=30.64, y=64.45, z=2.8, rx=-90, ry=0, rz=70)
    return s3d.group(name, piece)


def left_temple_body(name):
    piece = left_temple_arm(f"{name}_piece")
    piece = s3d.transform(piece, x=62.83, y=-0.75, z=5.15, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def right_temple_arm(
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


def left_temple_arm(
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


def spectacle_front(name, width=148.07, depth=40.86, height=17.89, rim_t=2.5, hinge_d=3.96, pin_d=1.75):
    half = rim_half(name, width / 2 - 1.1, depth / 2, rim_t)
    pad = nose_pad(rim_t, hinge_d)
    half = s3d.join(half, pad)
    twin = s3d.transform(s3d.copy(half), mirror="x")
    front = s3d.join(half, twin)
    lug = hinge(hinge_d, pin_d, height / 2, width / 2 - 3, 7.2)
    other = s3d.transform(s3d.copy(lug), mirror="x")
    return s3d.join(front, lug, other)


def rim_half(name, w, d, t):
    outline = s3d.poly(
        [
            (0, 14),
            s3d.spline(
                [
                    (0, 14),
                    (20, d - 1.1),
                    (45, 19),
                    (w, 12),
                    (w, 4),
                    (63, -9),
                    (59, -18),
                    (40, -20),
                    (18, -17),
                    (11, -10),
                    (7, 7),
                    (0, 10),
                ]
            ),
            (0, 14),
        ]
    )
    rim = s3d.at(s3d.extrude(name, outline, t), z=-t / 2)
    lens = s3d.spline(
        [(10, 9), (19, 16), (36, 17), (54, 14), (64, 8), (62, -5), (57, -15), (43, -18), (25, -17), (15, -12)],
        closed=True,
    )
    return s3d.pocket(rim, lens)


def nose_pad(t, d):
    return s3d.loft("nose support", s3d.station(t / 2, d, 17, x=10, y=0), s3d.station(t / 2 + d, d / 2, 11, x=9, y=2))


def hinge(d, bore, h, x, y):
    base = s3d.at(s3d.box("hinge base", d, 4, h - d / 2), x=x, y=y, z=-1.24)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(d), 4, both=True), rx=90, x=x, y=y, z=6.75)
    lug = s3d.join(base, barrel)
    return s3d.hole(lug, bore, on=s3d.Frame((x, y - 2, 6.75), normal=(0, -1, 0)))
