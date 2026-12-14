import sand3d as s3d


def part_a_assembly():
    left_upright = left_upright_body()
    lower_crossbar = sliding_crossbar(left_upright, "lower_crossbar", x=225.02, y=19.84, z=6.39)
    upper_crossbar = sliding_crossbar(left_upright, "upper_crossbar", x=225.02, y=19.84, z=723.94, range=(-711.2, 0))
    right_upright = upright(upper_crossbar, "right_upright", x=-450.09, z=-6.35)
    return s3d.assembly("part_a_assembly", left_upright, lower_crossbar, upper_crossbar, right_upright)


def sliding_crossbar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 711.2)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crossbar = s3d.at(crossbar_body(name), on=frame)
    s3d.joint(f"{name}_slide", crossbar, frame, kind="prismatic", range=range)
    return crossbar


def upright(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upright_body = s3d.at(right_upright_body(name), on=frame)
    s3d.joint(f"{name}_slide", upright_body, frame, kind="prismatic", range=(0, 6.4))
    return upright_body


def left_upright_body():
    slotted_upright_1 = s3d.transform(slotted_upright("slotted_upright_1"), x=233.37, y=0.04, z=361.99, rx=180, rz=180)
    return s3d.group("left_upright", slotted_upright_1)


def crossbar_body(name):
    piece = s3d.transform(crossbar(f"{name}_piece"), x=-225.04, y=-1, z=-3.17)
    return s3d.group(name, piece)


def right_upright_body(name):
    piece = s3d.transform(slotted_upright(f"{name}_piece"), x=-8.34, y=-19.81, z=-355.6)
    return s3d.group(name, piece)


def slotted_upright(name, width=16.69, depth=39.62, length=711.2):
    t = 2
    profile = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (-width / 2 + t, -depth / 2),
            (-width / 2 + t, depth / 2 - t),
            (width / 2, depth / 2 - t),
            (width / 2, depth / 2),
            (-width / 2, depth / 2),
        ]
    )
    part = s3d.extrude(name, profile, length, both=True)
    perforate_flange(part, width, depth, length)
    return part


def perforate_flange(part, width, depth, length):
    count = 59
    frames = s3d.grid(1, count, 0, length / (count - 1), on=s3d.local(part, 0, depth / 2, 0, rx=90))
    s3d.hole(part, 2.2, on=frames, depth=2)


def crossbar(name):
    return s3d.extrude(name, s3d.rect(450.09, 2.0), 6.35, both=True)
