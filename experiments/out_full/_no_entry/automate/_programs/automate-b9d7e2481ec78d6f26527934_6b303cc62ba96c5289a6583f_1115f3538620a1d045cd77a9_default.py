import sand3d as s3d


def storage_box():
    fixed_shell = fixed_shell_body()
    lid_carriage = lid(fixed_shell, "lid_carriage", x=49.96, y=-0.01, z=73.04)
    return s3d.assembly("storage_box", fixed_shell, lid_carriage, fixed_shell=fixed_shell, lid_carriage=lid_carriage)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_carriage = s3d.at(lid_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", lid_carriage, frame, kind="prismatic", range=(-67, 0))
    return lid_carriage


def fixed_shell_body():
    short_wall_1 = s3d.transform(short_wall("short_wall_1"), x=43.96, y=-0.01, z=36.54)
    long_wall_1 = s3d.transform(long_wall("long_wall_1"), x=-0.04, y=-19.01, z=36.54)
    bottom_plate_1 = s3d.transform(bottom_plate("bottom_plate_1"), x=-0.04, y=-0.01, z=3.04)
    short_wall_2 = s3d.transform(short_wall("short_wall_2"), x=-44.04, y=-0.01, z=36.54, rz=180)
    long_wall_2 = s3d.transform(long_wall("long_wall_2"), x=-0.04, y=18.99, z=36.54, rz=180)
    return s3d.group("fixed_shell", short_wall_1, long_wall_1, bottom_plate_1, short_wall_2, long_wall_2)


def lid_carriage_body(name):
    lid_plate_piece = s3d.transform(lid_plate(f"{name}_lid_plate"), x=-50, y=0, z=0)
    arch_handle_piece = s3d.transform(arch_handle(f"{name}_arch_handle"), x=-51.25, y=0, z=18.37)
    return s3d.group(name, lid_plate_piece, arch_handle_piece)


def short_wall(name, width=12, depth=50, height=73, step=3):
    cutback = width
    plan = s3d.poly(
        [
            (-width / 2, -depth / 2 + cutback),
            (-width / 2, depth / 2 - cutback),
            (width / 2, depth / 2),
            (width / 2, -depth / 2),
        ]
    )
    wall = s3d.extrude(name, plan, height)
    notch = s3d.extrude("lower_notch", s3d.rect(width / 2, depth - 2 * cutback), step)
    notch = s3d.at(notch, x=-width / 4)
    s3d.cut(wall, notch)
    wall = s3d.at(wall, z=-height / 2)
    return wall


def long_wall(name, length=100, thickness=12, height=73):
    half = length / 2
    half_thick = thickness / 2
    bevel = thickness
    outline = s3d.poly(
        [
            (-half, -half_thick),
            (half, -half_thick),
            (half - bevel, half_thick),
            (-half + bevel, half_thick),
        ]
    )
    wall = s3d.extrude(name, outline, height)
    return s3d.at(wall, z=-height / 2)


def lid_plate(name, w=100, d=50, h=12, inset=6):
    step = inset
    upper = s3d.at(s3d.extrude("upper", s3d.rect(w, d), step), z=h - step)
    lower = s3d.extrude("lower", s3d.rect(w - 2 * step, d - 2 * step), step)
    s3d.join(upper, lower)
    return s3d.transform(upper, z=-step)


def bottom_plate(name):
    return s3d.extrude(name, s3d.rect(88.0, 38.0), 6.0, both=True)


def arch_handle(name, width=50, depth=20, height=24.74):
    outer = width / 2
    inner = outer - (width - 45) / 2
    center = -height / 2
    outer_profile = s3d.poly(
        [
            s3d.arc(center=(0, center), r=outer, start=0, end=180),
            (-outer, center),
            (outer, center),
        ]
    )
    inner_profile = s3d.poly(
        [
            s3d.arc(center=(0, center), r=inner, start=0, end=180),
            (-inner, center),
            (inner, center),
        ]
    )
    shell = s3d.extrude(name, outer_profile, depth, both=True)
    cutter = s3d.extrude("opening", inner_profile, depth + 2, both=True)
    shell = s3d.cut(shell, cutter)
    return s3d.at(shell, rx=90)
