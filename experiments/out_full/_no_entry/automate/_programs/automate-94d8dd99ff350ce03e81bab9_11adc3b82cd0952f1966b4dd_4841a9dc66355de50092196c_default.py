import sand3d as s3d


def bench_clamp():
    part_d = part_d_body()
    sliding_carriage = carriage(part_d, "sliding_carriage", x=-27.49, y=19.07, z=25.38, ry=90)
    pivoting_lever = lever(part_d, "pivoting_lever", x=-59.87, y=-44.43, z=25.38, ry=90)
    return s3d.assembly("bench_clamp", part_d, sliding_carriage, pivoting_lever)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", guide_rod, frame, kind="prismatic", range=(-44.2, 0))
    return guide_rod


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    operating_lever = s3d.at(pivoting_lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", operating_lever, frame, kind="continuous")
    return operating_lever


def part_d_body():
    side_plate_1 = s3d.transform(side_plate("side_plate_1"), x=58.23, y=-31.73, z=42.09)
    side_plate_2 = s3d.transform(side_plate("side_plate_2"), x=-24.32, y=-31.73, z=42.09)
    base_plate_piece = s3d.transform(base_plate("base_plate"), x=16.96, y=-6.33, z=6.33)
    guide_rod_2 = s3d.transform(guide_rod("guide_rod_2"), x=8.7, y=-44.43, z=25.38, ry=90)
    guide_rod_3 = s3d.transform(guide_rod("guide_rod_3"), x=-23.23, y=90.82, z=124.56, ry=-73.71)
    return s3d.group("part_d_body", side_plate_1, side_plate_2, base_plate_piece, guide_rod_2, guide_rod_3)


def sliding_carriage_body(name):
    piece = s3d.transform(guide_rod(f"{name}_piece"), z=49.53)
    return s3d.group(name, piece)


def pivoting_lever_body(name):
    piece = s3d.transform(operating_lever(f"{name}_piece"), y=63.5, z=9.52, ry=-90)
    return s3d.group(name, piece)


def side_plate(name, thickness=6.35, length=127, height=84.22, hole_d=6.35, shaft_d=10.16):
    r = thickness / 2
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2 - r),
            (length / 2 - r, height / 2),
            (-length / 2, -height / 2),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    holes = [
        s3d.Frame((0, y, z), normal=(1, 0, 0))
        for y, z in ((50.8, 8.69), (50.8, -16.71), (43.18, 21.39), (-12.7, -16.71))
    ]
    s3d.hole(plate, hole_d, on=holes)
    s3d.hole(plate, shaft_d, on=s3d.Frame((0, 58.42, 37.03), normal=(1, 0, 0)))
    return plate


def guide_rod(name, width=6.35, depth=5.56, length=99.06):
    rod = s3d.extrude(name, s3d.polygon(6, width), length, both=True)
    return rod


def operating_lever(name, w=19.05, length=152.4, thickness=19.05, bore_d=6.35):
    bar = s3d.extrude(name, s3d.rect(w, length), thickness, both=True)
    s3d.hole(bar, bore_d, on=s3d.local(bar, 0, -63.5, 0, ry=90))
    notch = s3d.at(s3d.box("notch", w, 19.05, thickness / 2), y=53.975)
    s3d.cut(bar, notch)
    return bar


def base_plate(name):
    return s3d.extrude(name, s3d.rect(76.2, 177.8), 12.7, both=True)
