import math
import sand3d as s3d


def ring_pliers():
    fixed_handle = fixed_handle_body()
    moving_handle = plier_handle(fixed_handle, "moving_handle", x=0.04, y=34.19, z=4.65)
    return s3d.assembly("ring_pliers", fixed_handle, moving_handle, moving_handle=moving_handle)


def plier_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_handle = s3d.at(moving_handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", moving_handle, frame, kind="continuous")
    return moving_handle


def fixed_handle_body():
    plier_arm_1 = plier_arm("fixed_handle_piece")
    plier_arm_1 = s3d.transform(plier_arm_1, x=9.4, y=0.02, z=4.91, rx=0, ry=0, rz=0)
    return s3d.group("fixed_handle", plier_arm_1)


def moving_handle_body(name):
    piece = plier_arm(f"{name}_piece")
    piece = s3d.transform(piece, x=-9.36, y=-34.17, z=-0.25, rx=180, ry=0, rz=180)
    return s3d.group(name, piece)


def plier_arm(
    name,
    w=26.3,
    length=78.39,
    t=8.6,
    cx=-9.36,
    cy=19.17,
    outer_d=37,
    inner_d=23,
    pivot_y=34.17,
    pivot_d=7,
    edge_r=2,
    bore_d=3,
    recess_d=8,
    recess_depth=4.1,
):
    outer_r = outer_d / 2
    inner_r = inner_d / 2
    end_angle = -50
    a = math.radians(end_angle)
    outer_end = (cx + outer_r * math.cos(a), cy + outer_r * math.sin(a))
    inner_end = (cx + inner_r * math.cos(a), cy + inner_r * math.sin(a))
    outline = s3d.poly(
        [
            (cx, cy + outer_r),
            s3d.arc(center=(cx, cy), r=outer_r, start=90, end=end_angle),
            s3d.spline(
                [
                    outer_end,
                    (3.5, 0),
                    (7.2, -10),
                    (10, -22),
                    (w / 2 - edge_r - 0.3, -32),
                    (9, -length / 2 + 2.895),
                    (7, -34.5),
                    (2, -25),
                    (-1.8, -13),
                    (-3.4, 0),
                    inner_end,
                ]
            ),
            s3d.arc(center=(cx, cy), r=inner_r, start=end_angle, end=90),
            s3d.arc(center=(cx, pivot_y), r=pivot_d / 2, start=270, end=90 - 360),
        ]
    )
    arm = rounded_section(name, outline, t, edge_r)
    return pivot_hole(arm, bore_d, recess_d, recess_depth, cx, pivot_y, t)


def rounded_section(name, outline, t, r):
    arm = s3d.extrude(name, outline, t - 2 * r, both=True)
    overlap = r / 100
    for i in range(3):
        start = i * 90 / 3
        end = (i + 1) * 90 / 3
        a = math.radians(start)
        b = math.radians(end)
        shrink = r * (1 - math.cos(a))
        height = r * (math.sin(b) - math.sin(a))
        band = s3d.extrude("round", s3d.offset(outline, -shrink), height + overlap, taper=(start + end) / 2)
        band = s3d.at(band, z=t / 2 - r + r * math.sin(a) - overlap)
        lower = s3d.transform(s3d.copy(band), mirror="z")
        arm = s3d.join(arm, band, lower)
    return arm


def pivot_hole(arm, d, recess_d, depth, x, y, t):
    return s3d.hole(arm, d, on=s3d.Frame((x, y, t / 2)), cbore=(recess_d, depth))
