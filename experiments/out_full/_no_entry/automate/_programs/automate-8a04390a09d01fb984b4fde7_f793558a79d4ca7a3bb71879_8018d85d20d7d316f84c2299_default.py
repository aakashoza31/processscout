import math
import sand3d as s3d


def tubular_support():
    part_c = part_c_body()
    pivoting_bracket = bracket(part_c, "pivoting_bracket", x=78.13, y=-418.52, z=340.13, rx=89.92, ry=-0.01, rz=-90)
    return s3d.assembly("tubular_support", part_c, pivoting_bracket, pivoting_bracket=pivoting_bracket)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_bracket = s3d.at(pivoting_bracket_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivoting_bracket, frame, kind="continuous")
    return pivoting_bracket


def part_c_body():
    short_swept_elbow_1 = s3d.transform(
        short_swept_elbow("short_swept_elbow_1"), x=-115.49, y=403.75, z=346.02, rx=165, ry=0, rz=180
    )
    short_tube_1 = s3d.transform(
        tube("short_tube_1", bore=20.32, d=25.4, length=228.6), x=-19.09, y=-418.54, z=190.85, rx=89.99, ry=15.15, rz=0
    )
    long_tube_1 = s3d.transform(
        tube("long_tube_1", bore=20.32, d=25.4, length=508), x=-64.78, y=-113.76, z=18.85, rx=0, ry=0, rz=0
    )
    medium_tube_1 = s3d.transform(
        tube("medium_tube_1", bore=20.32, d=25.4, length=158.75), x=220.96, y=203.74, z=148.99, rx=90, ry=0.01, rz=0
    )
    offset_swept_elbow_1 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_1"), x=214.37, y=-399.51, z=43.38, rx=180, ry=14.99, rz=180
    )
    offset_swept_elbow_2 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_2"), x=195.57, y=203.74, z=260.12, rx=-90.01, ry=0, rz=-90
    )
    offset_swept_elbow_3 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_3"), x=-58.91, y=-399.5, z=43.75, rx=180, ry=-15.15, rz=180
    )
    short_swept_elbow_2 = s3d.transform(
        short_swept_elbow("short_swept_elbow_2"), x=-204.39, y=403.75, z=346.02, rx=15, ry=0, rz=0
    )
    short_tube_2 = s3d.transform(
        tube("short_tube_2", bore=20.32, d=25.4, length=228.6), x=174.94, y=-418.54, z=190.59, rx=89.99, ry=-14.99, rz=0
    )
    medium_tube_2 = s3d.transform(
        tube("medium_tube_2", bore=20.32, d=25.4, length=158.75), x=-64.78, y=203.74, z=149.01, rx=90, ry=0, rz=0
    )
    offset_swept_elbow_4 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_4"), x=-39.38, y=203.74, z=260.13, rx=-90, ry=0, rz=90
    )
    offset_swept_elbow_5 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_5"), x=-64.78, y=178.34, z=37.88, rx=90, ry=0, rz=180
    )
    stub_tube_1 = s3d.transform(
        tube("stub_tube_1", bore=20.32, d=25.4, length=120.65), x=-223.44, y=308.68, z=320.54, rx=15, ry=0, rz=0
    )
    medium_tube_3 = s3d.transform(
        tube("medium_tube_3", bore=20.32, d=25.4, length=158.75), x=78.1, y=203.74, z=279.18, rx=0, ry=0, rz=90
    )
    stub_tube_2 = s3d.transform(
        tube("stub_tube_2", bore=20.32, d=25.4, length=120.65), x=-96.44, y=308.68, z=320.54, rx=15, ry=0, rz=0
    )
    angled_swept_elbow_1 = s3d.transform(
        angled_swept_elbow("angled_swept_elbow_1"), x=117.88, y=-418.53, z=325.39, rx=134.51, ry=89.99, rz=-135.49
    )
    long_tube_2 = s3d.transform(
        tube("long_tube_2", bore=20.32, d=25.4, length=508), x=220.94, y=-113.76, z=18.83, rx=0, ry=0, rz=0
    )
    angled_swept_elbow_2 = s3d.transform(
        angled_swept_elbow("angled_swept_elbow_2"), x=38.34, y=-418.52, z=325.49, rx=-87.49, ry=89.85, rz=-177.49
    )
    offset_swept_elbow_6 = s3d.transform(
        offset_swept_elbow("offset_swept_elbow_6"), x=220.94, y=178.34, z=37.86, rx=90, ry=-0.01, rz=180
    )
    return s3d.group(
        "part_c_body",
        short_swept_elbow_1,
        short_tube_1,
        long_tube_1,
        medium_tube_1,
        offset_swept_elbow_1,
        offset_swept_elbow_2,
        offset_swept_elbow_3,
        short_swept_elbow_2,
        short_tube_2,
        medium_tube_2,
        offset_swept_elbow_4,
        offset_swept_elbow_5,
        stub_tube_1,
        medium_tube_3,
        stub_tube_2,
        angled_swept_elbow_1,
        long_tube_2,
        angled_swept_elbow_2,
        offset_swept_elbow_6,
    )


def pivoting_bracket_body(name):
    piece = s3d.transform(mounting_bracket(f"{name}_piece"), x=-185.68, y=23.33, z=0, rx=0, ry=90, rz=97.58)
    return s3d.group(name, piece)


def short_swept_elbow(name, width=88.9, depth=76.2, outer_d=25.4, wall=2.54):
    rx = width - outer_d
    ry = depth - outer_d
    cx = width / 2
    cy = -depth / 2
    path = s3d.spline(
        [(cx - rx, cy, 0), (cx - rx * 0.75, cy + ry * 0.75, 0), (cx, cy + ry, 0)],
        tangents=((0, 1, 0), (1, 0, 0)),
    )
    tube = s3d.sweep(name, s3d.circle(outer_d), path)
    return hollow_bend(tube, wall)


def hollow_bend(tube, wall):
    return s3d.shell(tube, wall, open="start end")


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def offset_swept_elbow(name, width=25.4, length=63.5, height=76.2, wall=2.54):
    run = length - width / 2
    rise = height - width / 2
    y0 = -length / 2 + width / 2
    z0 = -height / 2
    path = s3d.spline(
        [(0, y0, z0), (0, y0 + run / 4, z0 + rise * 3 / 4), (0, length / 2, height / 2 - width / 2)],
        tangents=((0, 0, 1), (0, 1, 0)),
    )
    outer = s3d.sweep(name, s3d.circle(width), path)
    return s3d.shell(outer, wall, open="start end")


def mounting_bracket(name, width=30.48, length=406.4, height=95.25):
    half_h = height / 2
    top = half_h
    underside = -3.18
    tab_end = -length / 2 + 44.45
    tip_top = length / 2 - 47.625
    outline = s3d.poly(
        [
            (-length / 2, -half_h),
            (-length / 2, top),
            (tip_top, top),
            (length / 2, underside),
            (tab_end, underside),
            (tab_end, -half_h),
        ]
    )
    part = s3d.extrude(name, outline, width, both=True)
    part = s3d.at(part, rx=90, rz=90)
    return part


def angled_swept_elbow(name, outer_d=25.4, inner_d=20.4, width=55.33, length=79.53, turn=75):
    angle = math.radians(turn)
    outlet_x = math.sin(angle)
    outlet_y = -math.cos(angle)
    start_x = -width / 2 + outer_d / 2
    end_x = width / 2 + outer_d / 2 * outlet_y
    end_y = -length / 2 + outer_d / 2 * outlet_x
    path = s3d.spline(
        [(start_x, length / 2, 0), (start_x + outer_d / 2 / 2, 0, 0), (end_x, end_y, 0)],
        tangents=((0, -1, 0), (outlet_x, outlet_y, 0)),
    )
    elbow = s3d.sweep(name, s3d.circle(outer_d), path)
    return hollow_elbow(elbow, (outer_d - inner_d) / 2)


def hollow_elbow(elbow, wall):
    return s3d.shell(elbow, wall, open="start end")
