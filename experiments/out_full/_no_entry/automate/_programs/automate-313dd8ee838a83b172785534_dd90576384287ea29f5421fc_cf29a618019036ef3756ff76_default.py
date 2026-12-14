import sand3d as s3d
import math


def linear_stage():
    platform = platform_body()
    pivot = spinning_pivot(platform, "pivot", x=89.04, y=44.78, z=10.76, rx=-90, ry=1.02)
    return s3d.assembly("linear_stage", platform, pivot, platform=platform, pivot=pivot)


def spinning_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot = s3d.at(pivot_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivot, frame, kind="continuous")
    return pivot


def platform_body():
    mounting_plate_piece = s3d.transform(
        mounting_plate("mounting_plate_piece"), x=0.04, y=58.03, z=12.3, rx=90, ry=0, rz=0
    )
    guide_rod_1 = s3d.transform(guide_rod("guide_rod_1"), x=-80.96, y=-19.02, z=8.35, rx=90, ry=0, rz=0)
    rod_carriage_1 = s3d.transform(rod_carriage("rod_carriage_1"), x=-80.96, y=83.03, z=11.35, rx=90, ry=0, rz=0)
    rod_carriage_2 = s3d.transform(rod_carriage("rod_carriage_2"), x=-80.96, y=33.03, z=11.35, rx=90, ry=0, rz=0)
    guide_rod_2 = s3d.transform(guide_rod("guide_rod_2"), x=89.04, y=-19.02, z=8.35, rx=90, ry=0, rz=0)
    shaft_clamp_piece = s3d.transform(shaft_clamp("shaft_clamp_piece"), x=88.96, y=125.98, z=6.26, rx=90, ry=1.02, rz=0)
    rod_carriage_3 = s3d.transform(rod_carriage("rod_carriage_3"), x=89.04, y=48.03, z=11.35, rx=90, ry=0, rz=0)
    return s3d.group(
        "platform",
        mounting_plate_piece,
        guide_rod_1,
        rod_carriage_1,
        rod_carriage_2,
        guide_rod_2,
        shaft_clamp_piece,
        rod_carriage_3,
    )


def pivot_body(name):
    piece = s3d.transform(pivot_shaft(f"{name}_piece"), x=0, y=0, z=43.1, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def mounting_plate(name, width=227, thickness=18.09, height=222, sheet=5, hole_d=3.2):
    a = width / 2
    b = height / 2
    outline = s3d.mirror(
        s3d.poly(
            [
                (-a, 0),
                (-a, 4),
                (-96, 21),
                (-96, 52),
                (-87, 61),
                (-87, 76),
                (-a, 102),
                (-a, 107),
                (-109.5, b),
                (-105.5, b),
                (-64, 70),
                (-43, 70),
                (-2, b),
                (6, b),
                (47.5, 70),
                (64, 70),
                (105.5, b),
                (109.5, b),
                (a, 107),
                (a, 103),
                (75.5, 65),
                (75.5, 42),
                (a, 4),
                (a, 0),
            ]
        ),
        flip="y",
    )
    plate = s3d.extrude(name, outline, sheet, both=True)
    cut_windows(plate, sheet)
    cut_fasteners(plate, hole_d, width, height)
    cut_keyways(plate, sheet)
    plate = s3d.at(plate, rx=90, y=(thickness - sheet) / 2)
    boss = s3d.at(s3d.cylinder("rear pin", 10, thickness - sheet), rx=90, x=-102, y=(thickness / 2 - sheet), z=0)
    return s3d.join(plate, boss)


def cut_windows(plate, sheet):
    top = s3d.extrude(
        "upper aperture",
        s3d.poly([(-34.5, 61), (-1, 95), (6, 95), (38.5, 63), (38.5, 44), (22, 28), (-18, 28), (-34.5, 44)]),
        sheet * 2,
        both=True,
    )
    bottom = s3d.transform(s3d.copy(top), mirror="y")
    left = s3d.extrude(
        "left aperture",
        s3d.poly([(-76, 4), (-52.5, 28), (-36, 28), (-15.5, 8), (-15.5, -8), (-36, -28), (-52.5, -28), (-76, -4)]),
        sheet * 2,
        both=True,
    )
    right = s3d.extrude(
        "right aperture",
        s3d.poly([(20, 8), (47.5, 35.5), (64, 35.5), (74, 25), (74, -25), (64, -35.5), (47.5, -35.5), (20, -8)]),
        sheet * 2,
        both=True,
    )
    return s3d.cut(plate, top, bottom, left, right)


def cut_fasteners(plate, d, width, height):
    s3d.hole(plate, d, on=s3d.grid(2, 2, width - 12, height - 12))
    s3d.hole(plate, d, on=s3d.grid(1, 2, 0, height - 12).move(x=2.5))
    s3d.hole(plate, d, on=s3d.grid(2, 1, width - 12, 0))
    s3d.hole(plate, d, on=s3d.grid(1, 3, 0, 19).move(x=3))
    s3d.hole(plate, d, on=s3d.grid(2, 2, 20, 20).move(x=-81, y=35))
    s3d.hole(plate, d, on=s3d.grid(2, 2, 20, 20).move(x=-81, y=-35))
    s3d.hole(plate, d, on=s3d.grid(2, 1, 20, 0).move(x=89))
    s3d.hole(plate, d, on=s3d.grid(1, 2, 0, 10).move(x=-78, y=60))
    return plate


def cut_keyways(plate, sheet):
    tool = s3d.extrude("keyway", s3d.rect(9, 20), sheet * 2, both=True)
    cap = s3d.at(s3d.extrude("ends", s3d.slot(17, 6), sheet * 2, both=True), on=s3d.grid(1, 2, 0, 20))
    s3d.join(tool, cap)
    twin = s3d.at(s3d.copy(tool), x=-81, y=-35)
    s3d.at(tool, x=-81, y=35)
    other = s3d.at(s3d.extrude("right keyway", s3d.rect(11, 24), sheet * 2, both=True), x=89)
    return s3d.cut(plate, tool, twin, other)


def guide_rod(name):
    return s3d.extrude(name, s3d.rect(12.1, 8.0), 300.0, both=True)


def rod_carriage(name, width=27.1, depth=10, height=45.4):
    inner = width - 15
    profile = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (-inner / 2, -depth / 2),
            (-inner / 2, depth / 2 - 4),
            (inner / 2, depth / 2 - 4),
            (inner / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, depth / 2),
            (-width / 2, depth / 2),
        ]
    )
    body = s3d.extrude(name, profile, height, both=True)
    holes = s3d.grid(2, 2, width - 7.1, 20, on=s3d.Frame((0, 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(body, 3, on=holes, depth=6)
    return body


def pivot_shaft(name, shaft_d=8, shaft_length=61.2, collar_d=15, collar_length=25):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_length, both=True), z=12.5)
    collar = s3d.at(s3d.extrude(name, s3d.circle(collar_d), collar_length, both=True), z=-30.6)
    s3d.join(shaft, collar)
    return shaft


def shaft_clamp(name, w=26, d=12, h=10, hole_d=3.5, bore_d=7.99):
    inset = w * 0.17
    side_height = d * 0.42
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-w / 2, -d / 2),
                (w / 2, -d / 2),
                (w / 2, -d / 2 + side_height),
                (w / 2 - inset, d / 2),
                (-w / 2 + inset, d / 2),
                (-w / 2, -d / 2 + side_height),
            ]
        ),
        h,
        both=True,
    )
    s3d.hole(body, hole_d, on=s3d.grid(2, 1, 11).move(y=-2.5))
    s3d.hole(body, bore_d, on=(0, 4.49))
    return body
