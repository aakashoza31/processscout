import sand3d as s3d


def four_rod_linear_guide():
    part_b = part_b_body()
    upper_carriage = carriage(part_b, "upper_carriage", x=24.33, y=8.65, z=260.42, rx=-4.55, ry=-0.29, rz=0.8)
    lower_carriage = carriage(
        part_b, "lower_carriage", x=25.63, y=-8.04, z=50.57, rx=175.45, ry=-0.29, rz=0.8, range=(-157.8, 42.2)
    )
    return s3d.assembly("four_rod_linear_guide", part_b, upper_carriage, lower_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-162.8, 37.2)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=range)
    return role


def part_b_body():
    guide_rod_1 = s3d.transform(guide_rod("part_b_guide_rod_1"), x=-25, y=-0.59, z=152.75, rx=-4.55, ry=-0.35, rz=0)
    guide_rod_2 = s3d.transform(guide_rod("part_b_guide_rod_2"), x=25, y=0.11, z=153, rx=-4.55, ry=-0.35, rz=0)
    mounting_plate_1 = s3d.transform(
        mounting_plate("part_b_mounting_plate"), x=0, y=-0.24, z=152.88, rx=-4.55, ry=-0.29, rz=0.8
    )
    guide_rod_3 = s3d.transform(guide_rod("part_b_guide_rod_3"), x=0.34, y=-25.16, z=154.86, rx=-4.55, ry=-0.35, rz=0)
    guide_rod_4 = s3d.transform(guide_rod("part_b_guide_rod_4"), x=-0.34, y=24.68, z=150.89, rx=-4.55, ry=-0.35, rz=0)
    return s3d.group("part_b_body", guide_rod_1, guide_rod_2, mounting_plate_1, guide_rod_3, guide_rod_4)


def carriage_body(name):
    piece = s3d.transform(linear_bearing(f"{name}_piece"), x=-25, y=0, z=-45, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def linear_bearing(name, d=100, h=100, bore_d=33, bore_r=25):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h), z=-h / 2)
    s3d.hole(body, bore_d, on=s3d.ring(4, bore_r))
    s3d.chamfer(body, 5, edges="top bottom", angle=45)
    return body


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(33.0), 300.0, both=True))


def mounting_plate(name, width=100, depth=100, thickness=10, bore_diameter=33, pattern_radius=25):
    half = s3d.extrude(name, s3d.rect(width, depth), thickness / 2, taper=30)
    other_half = s3d.transform(s3d.copy(half), mirror="z")
    plate = s3d.join(half, other_half)
    s3d.hole(plate, bore_diameter, on=s3d.ring(4, pattern_radius))
    return plate
