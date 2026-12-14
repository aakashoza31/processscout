import math
import sand3d as s3d


def eyeglasses():
    right_earpiece = right_earpiece_body()
    part_c_body = eyeglasses_front(right_earpiece, "part_c_body", x=-65.79, y=2.82, z=15.72, rx=90, ry=70)
    left_earpiece = temple(part_c_body, "left_earpiece", x=48.6, y=133.52, rz=145)
    return s3d.assembly("eyeglasses", right_earpiece, part_c_body, left_earpiece)


def eyeglasses_front(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_c_body = s3d.at(part_c_body_body(f"{name}", x=30.64, y=64.45, z=2.8, rx=-90, ry=0, rz=70), on=frame)
    s3d.joint(f"{name}_spin", part_c_body, frame, kind="continuous")
    return part_c_body


def temple(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_earpiece = s3d.at(left_earpiece_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_earpiece, frame, kind="continuous")
    return left_earpiece


def right_earpiece_body():
    right_temple_piece = s3d.transform(right_temple("right_temple_piece"), x=-87.98, y=-2.33, z=74.5, ry=70)
    return s3d.group("right_earpiece", right_temple_piece)


def part_c_body_body(name, x=30.64, y=64.45, z=2.8, rx=-90, ry=0, rz=70):
    piece = s3d.transform(glasses_front(f"{name}_piece"), x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.group(name, piece)


def left_earpiece_body(name):
    piece = s3d.transform(left_temple(f"{name}_piece"), x=62.83, y=-0.75, z=5.15, rx=-90)
    return s3d.group(name, piece)


def right_temple(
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


def left_temple(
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


def glasses_front(name, w=148.07, d=40.86, h=17.89, rim=3, hinge_d=3.96, bore_d=1.75):
    frame = rim_half(name, w, d, rim)
    s3d.join(frame, s3d.transform(s3d.copy(frame), mirror="x"))
    glasses_front_add_hinge(frame, w, hinge_d, bore_d)
    return frame


def rim_half(name, w, d, rim):
    outline = s3d.poly(
        [
            (0, 14),
            s3d.spline([(0, 14), (-16, 18), (-35, d / 2), (-54, 18), (-w / 2, 12)]),
            (-w / 2, 3),
            (-68, 3),
            s3d.spline(
                [(-68, 3), (-64, -9), (-58, -18), (-45, -d / 2), (-25, -19), (-14, -14), (-10, -4), (-6, 8), (0, 10)]
            ),
        ]
    )
    part = s3d.extrude(name, outline, rim, both=True)
    aperture = s3d.spline(
        [
            (-65, 10),
            (-56, 15),
            (-36, 18),
            (-19, 16),
            (-10, 10),
            (-10, 3),
            (-14, -11),
            (-20, -16),
            (-36, -18),
            (-52, -18),
            (-59, -14),
            (-63, -4),
        ],
        closed=True,
    )
    s3d.pocket(part, aperture)
    return part


def glasses_front_add_hinge(part, w, diameter, bore):
    tab = s3d.at(s3d.extrude("hinge foot", s3d.rect(6, 9), 1), x=w / 2 - 3, y=7.2, z=0.5)
    lug = s3d.at(s3d.extrude("hinge lug", s3d.circle(diameter), 4, both=True), x=71.04, y=7.2, z=6.75, rx=90)
    web = s3d.at(s3d.box("hinge web", diameter, 4, 5.25), x=71.04, y=7.2, z=1.5)
    s3d.join(tab, lug, web)
    s3d.hole(tab, bore, on=s3d.Frame((71.04, 9.2, 6.75), normal=(0, 1, 0)))
    s3d.join(part, tab, s3d.transform(s3d.copy(tab), mirror="x"))
