import sand3d as s3d


def dual_rod_stand():
    part_d = part_d_body()
    left_guide_rod = rod(part_d, "left_guide_rod", x=-119.93, y=-95.07, z=6.98, rx=180)
    right_guide_rod = adjustable_guide_rod(part_d, "right_guide_rod", x=-119.84, y=94.28, z=9.97, rx=-180, rz=0.83)
    left_rod_cap = rod_cap(left_guide_rod, "left_rod_cap", z=-135)
    left_cross_clamp = sliding_spinning_cross_clamp(left_guide_rod, "left_cross_clamp", z=-155.93, rx=-180)
    right_rod_cap = rod_cap(right_guide_rod, "right_rod_cap", z=-135, piece_rz=0.83)
    right_cross_clamp = sliding_spinning_cross_clamp(
        right_guide_rod, "right_cross_clamp", z=-120.96, rz=7.69, range=(-114.6, 120.4)
    )
    return s3d.assembly(
        "dual_rod_stand",
        part_d,
        left_guide_rod,
        right_guide_rod,
        left_rod_cap,
        left_cross_clamp,
        right_rod_cap,
        right_cross_clamp,
    )


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod = s3d.at(guide_rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", guide_rod, frame, kind="continuous")
    return guide_rod


def adjustable_guide_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod = s3d.at(guide_rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", guide_rod, frame, kind="prismatic", range=(0, 10))
    s3d.joint(f"{name}_spin", guide_rod, frame, kind="continuous")
    return guide_rod


def rod_cap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    flanged_socket = s3d.at(rod_cap_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", flanged_socket, frame, kind="continuous")
    return flanged_socket


def sliding_spinning_cross_clamp(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-121.5, 113.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cross_clamp = s3d.at(cross_clamp_body(name), on=frame)
    s3d.joint(f"{name}_slide", cross_clamp, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", cross_clamp, frame, kind="continuous")
    return cross_clamp


def part_d_body():
    flanged_socket_1 = s3d.transform(flanged_socket("flanged_socket_1"), x=-119.93, y=-95.07, z=12.48)
    flanged_socket_2 = s3d.transform(flanged_socket("flanged_socket_2"), x=-119.84, y=94.28, z=12.48)
    flanged_socket_3 = s3d.transform(flanged_socket("flanged_socket_3"), x=138.83, y=-103.63, z=12.48)
    base_plate_piece = s3d.transform(base_plate("base_plate"), x=-0.02, y=0.04, z=2.48)
    flanged_socket_6 = s3d.transform(flanged_socket("flanged_socket_6"), x=128.99, y=109.69, z=12.48)
    return s3d.group(
        "part_d_body", flanged_socket_1, flanged_socket_2, flanged_socket_3, base_plate_piece, flanged_socket_6
    )


def guide_rod_body(name):
    piece = s3d.transform(guide_rod(f"{name}_piece"), z=-135)
    return s3d.group(name, piece)


def rod_cap_body(name, rz=0):
    piece = s3d.transform(flanged_socket(f"{name}_piece"), z=-127.5, rz=rz)
    return s3d.group(name, piece)


def cross_clamp_body(name):
    piece = s3d.transform(cross_clamp(f"{name}_piece"), x=4.75, y=4.75, z=-16.9, rx=180)
    return s3d.group(name, piece)


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.1), 270.0, both=True))


def flanged_socket(name, flange_d=40, flange_h=3, neck_d=16, neck_h=8.5, bore_d=10.2):
    flange_r = flange_d / 2
    neck_r = neck_d / 2
    flange_bottom = -7.5
    flange_top = flange_bottom + flange_h
    neck_bottom = -2.5
    neck_top = neck_bottom + neck_h
    top = 7.5
    profile = [
        (0, flange_bottom),
        (flange_r, flange_bottom),
        (flange_r, flange_top),
        (flange_r - 2, neck_bottom),
        (neck_r, neck_bottom),
        (neck_r, neck_top),
        (neck_r - 1.5, top),
        (0, top),
    ]
    body = s3d.revolve(name, profile)
    upper_bore = s3d.extrude("upper bore", s3d.circle(bore_d), 13, both=True)
    upper_bore = s3d.at(upper_bore, z=1)
    lower_bore = s3d.extrude("lower bore", s3d.circle(4.1), 2, both=True)
    lower_bore = s3d.at(lower_bore, z=-6.5)
    s3d.cut(body, upper_bore, lower_bore)
    return body


def cross_clamp(name, width=25.5, height=35, bore_d=10.2, boss_d=16, bevel=1.3, mouth=0.6):
    shift = (width - boss_d) / 2
    arm = width / 2 + shift
    upright = s3d.at(s3d.extrude(name, s3d.circle(boss_d), height, both=True), x=-shift, y=shift)
    s3d.chamfer(upright, bevel, edges="top bottom")
    branch = radial_boss("x_boss", boss_d, arm, bevel)
    branch = s3d.at(branch, x=-shift, y=shift, ry=90)
    other = radial_boss("y_boss", boss_d, arm, bevel)
    other = s3d.at(other, x=-shift, y=shift, rx=90)
    part = s3d.join(upright, branch, other)
    s3d.hole(part, bore_d, on=s3d.Frame((-shift, shift, height / 2)), csk=(bore_d + 2 * mouth, 90))
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((-shift, shift, -height / 2), normal=(0, 0, -1)),
        depth=mouth,
        csk=(bore_d + 2 * mouth, 90),
    )
    s3d.hole(
        part, bore_d, on=s3d.Frame((width / 2, shift, 0), normal=(1, 0, 0)), depth=arm, csk=(bore_d + 2 * mouth, 90)
    )
    s3d.hole(
        part, bore_d, on=s3d.Frame((-shift, -width / 2, 0), normal=(0, -1, 0)), depth=arm, csk=(bore_d + 2 * mouth, 90)
    )
    return part


def radial_boss(name, diameter, length, bevel):
    boss = s3d.cylinder(name, diameter, length)
    return s3d.chamfer(boss, bevel, edges="top")


def base_plate(name):
    return s3d.extrude(name, s3d.rect(350.0, 300.0), 5.0, both=True)
