import sand3d as s3d


def part_c_assembly():
    part_c = part_c_body()
    left_post_carriage = post_support(part_c, "left_post_carriage", x=-261.9, y=-261.91, z=153.7, rx=180)
    upper_rail_carriage = rail(part_c, "upper_rail_carriage", x=-261.9, y=-261.91, z=666.17)
    right_post_carriage = post_mount(part_c, "right_post_carriage", x=-261.9, y=261.91, z=153.7)
    lower_rail_carriage = rail(part_c, "lower_rail_carriage", x=-261.9, y=261.91, z=214.66, range=(-61, 0))
    end_rail_carriage = rail(upper_rail_carriage, "end_rail_carriage", x=523.83, z=-179.04, rz=90, range=(0, 179))
    left_end_post_carriage = post_mount(end_rail_carriage, "left_end_post_carriage", z=-331.04, range=(0, 179.9))
    right_end_post_carriage = post_support(
        end_rail_carriage, "right_end_post_carriage", x=523.83, z=-331.04, rx=180, range=(-179.9, 0)
    )
    return s3d.assembly(
        "part_c_assembly",
        part_c,
        left_post_carriage,
        upper_rail_carriage,
        right_post_carriage,
        lower_rail_carriage,
        end_rail_carriage,
        left_end_post_carriage,
        right_end_post_carriage,
    )


def post_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-35.6, 35.6)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    post_support = s3d.at(post_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", post_support, frame, kind="prismatic", range=range)
    return post_support


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-512.5, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(rail_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", rail, frame, kind="prismatic", range=range)
    return rail


def post_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-35.6, 35.6)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    post_mount = s3d.at(post_carriage_body_(name), on=frame)
    s3d.joint(f"{name}_slide", post_mount, frame, kind="prismatic", range=range)
    return post_mount


def part_c_body():
    crossbar_3 = crossbar("crossbar_3")
    crossbar_3 = s3d.transform(crossbar_3, x=-261.9, y=0, z=179.1)
    return s3d.group("part_c_body", crossbar_3)


def post_carriage_body(name):
    spacer_ring = s3d.transform(tube(f"{name}_spacer_ring", d=45.72, length=2.54, bore=38.1), z=1.27)
    upright_post = s3d.transform(tube(f"{name}_upright_post", d=38.1, length=355.6, bore=35.56), z=-24.13)
    return s3d.group(name, spacer_ring, upright_post)


def rail_carriage_body(name):
    piece = s3d.transform(crossbar(f"{name}_piece"), x=261.91, z=25.4, rz=90)
    return s3d.group(name, piece)


def post_carriage_body_(name):
    upright_post = s3d.transform(tube(f"{name}_upright_post", d=38.1, length=355.6, bore=35.56), z=24.13)
    spacer_ring = s3d.transform(tube(f"{name}_spacer_ring", d=45.72, length=2.54, bore=38.1), z=-1.27)
    return s3d.group(name, upright_post, spacer_ring)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def crossbar(name, width=40.64, length=564.47, height=50.8):
    shaft_d = 38.1
    bore_d = 35.56
    shaft_len = 508
    end_y = length / 2 - width / 2
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True)
    shaft = s3d.hole(shaft, bore_d, depth=shaft_len)
    shaft = s3d.at(shaft, rx=90)
    collar = s3d.extrude("collar", s3d.circle(width), height, both=True)
    collar = s3d.hole(collar, shaft_d, depth=height)
    collars = s3d.at(collar, on=s3d.ring(2, end_y, start=90, angle=180))
    s3d.join(shaft, collars)
    return shaft
