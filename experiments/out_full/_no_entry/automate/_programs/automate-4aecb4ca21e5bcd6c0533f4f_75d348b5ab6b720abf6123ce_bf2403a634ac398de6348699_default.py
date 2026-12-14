import math
import sand3d as s3d


def flanged_bar_handle():
    handle_bar = handle_bar_body()
    spindle_carriage = spindle(handle_bar, "spindle_carriage", x=0.89, y=0.02, z=75.74, ry=-90)
    cap_carriage = end_cap(handle_bar, "cap_carriage", x=98.64, y=0.02, z=75.74, ry=90)
    return s3d.assembly("flanged_bar_handle", handle_bar, spindle_carriage, cap_carriage)


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_carriage = s3d.at(spindle_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", spindle_carriage, frame, kind="prismatic", range=(-113.8, 0))
    s3d.joint(f"{name}_spin", spindle_carriage, frame, kind="continuous")
    return spindle_carriage


def end_cap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cap_carriage = s3d.at(cap_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", cap_carriage, frame, kind="prismatic", range=(-134.2, 0))
    s3d.joint(f"{name}_spin", cap_carriage, frame, kind="continuous")
    return cap_carriage


def handle_bar_body():
    grip_tube_piece = grip_tube("handle_bar_piece")
    grip_tube_piece = s3d.transform(grip_tube_piece, x=0.89, y=0.02, z=75.74, rx=0, ry=0, rz=0)
    return s3d.group("handle_bar", grip_tube_piece)


def spindle_carriage_body(name):
    spindle_carriage_piece = flanged_spindle(f"{name}_piece")
    spindle_carriage_piece = s3d.transform(spindle_carriage_piece, x=0, y=0, z=83.31, rx=0, ry=90, rz=0)
    return s3d.group(name, spindle_carriage_piece)


def cap_carriage_body(name):
    cap_carriage_piece = domed_end_cap(f"{name}_piece")
    cap_carriage_piece = s3d.transform(cap_carriage_piece, x=0, y=0, z=-5.06, rx=0, ry=-90, rz=0)
    return s3d.group(name, cap_carriage_piece)


def grip_tube(name):
    ob = s3d.extrude(name, s3d.circle(71.12), 175.26, both=True)
    s3d.hole(ob, 50.8)
    return s3d.at(ob, ry=90)


def flanged_spindle(
    name,
    length=114.28,
    diameter=151.53,
    bore_d=46.44,
    shaft_d=51.52,
    shaft_length=61.84,
    flange_t=1.51,
    waist_x=-36,
    waist_r=54,
    bend_x=-20,
    bend_r=46,
):
    end = length / 2
    neck = end - shaft_length
    rim = diameter / 2
    outer = shaft_d / 2
    inner = bore_d / 2
    wall = outer - inner
    outline = s3d.poly(
        [
            (rim, -end),
            (rim, -end + flange_t),
            s3d.spline([(rim, -end + flange_t), (68, -47), (61, -40), (waist_r, waist_x)]),
            s3d.spline([(waist_r, waist_x), (bend_r, bend_x), (36, -12), (outer, neck)]),
            (outer, end),
            (inner, end),
            (inner, neck - flange_t),
            s3d.spline(
                [
                    (inner, neck - flange_t),
                    (33, -13),
                    (bend_r - wall, bend_x - flange_t),
                    (waist_r - wall, waist_x - flange_t),
                ]
            ),
            s3d.spline([(waist_r - wall, waist_x - flange_t), (59, -41), (66, -48), (rim, -end)]),
        ]
    )
    return s3d.at(s3d.revolve(name, outline), ry=90)


def domed_end_cap(
    name,
    length=92.15,
    diameter=114.56,
    tube_d=78.74,
    bore_d=73.66,
    mouth_d=46.1,
    flange_x=12.08,
    flange_t=3.23,
    outer_length=80.32,
    inner_length=82.03,
    lip_length=3.3,
):
    end = length / 2
    root = -end
    shoulder = root + outer_length
    bore_end = root + inner_length
    r = diameter / 2
    wall = (tube_d - bore_d) / 2
    profile = s3d.poly(
        [
            (tube_d / 2, root),
            (tube_d / 2, shoulder),
            s3d.spline([(tube_d / 2, shoulder), (r - wall, flange_x)]),
            (r - wall, flange_x),
            (r, flange_x),
            (r, flange_x + flange_t),
            s3d.spline(
                [
                    (r, flange_x + flange_t),
                    (r - wall * 2, 24),
                    (48.26, 30.95),
                    (39, 39),
                    (mouth_d / 2 + wall * 2, end),
                ]
            ),
            (mouth_d / 2, end),
            (mouth_d / 2, end - lip_length),
            (bore_d / 2, bore_end),
            (bore_d / 2, root),
        ]
    )
    cap = s3d.revolve(name, profile)
    return s3d.at(cap, ry=90)
