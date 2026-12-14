import sand3d as s3d


def part_a_assembly():
    near_crossbar = near_crossbar_body()
    left_rail = side_rail(near_crossbar, "left_rail", side=-1)
    right_rail = side_rail(near_crossbar, "right_rail")
    far_crossbar = spinning_crossbar(right_rail, "far_crossbar", z=-1640, rx=180, rz=90)
    return s3d.assembly(
        "part_a_assembly",
        near_crossbar,
        left_rail,
        right_rail,
        far_crossbar,
        near_crossbar=near_crossbar,
        left_rail=left_rail,
        right_rail=right_rail,
        far_crossbar=far_crossbar,
    )


def side_rail(parent, name, side=1):
    frame = s3d.local(parent, -820, 135 * side, 15, 0, -90, 0)
    rail = s3d.at(rail_body(name), on=frame)
    s3d.joint(f"{name}_spin", rail, frame, kind="continuous")
    return rail


def spinning_crossbar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bar = s3d.at(far_crossbar_body(name), on=frame)
    s3d.joint(f"{name}_spin", bar, frame, kind="continuous")
    return bar


def near_crossbar_body():
    piece = s3d.transform(crossbar("crossbar_2"), x=-822.5, y=0, z=15)
    return s3d.group("near_crossbar", piece)


def rail_body(name):
    piece = s3d.transform(longitudinal_rail(f"{name}_piece"), x=0, y=0, z=-820, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def far_crossbar_body(name):
    piece = s3d.transform(crossbar(f"{name}_piece"), x=-135, y=0, z=2.5, rx=0, ry=90, rz=90)
    return s3d.group(name, piece)


def crossbar(name, thickness=5, length=300, height=30):
    bar = s3d.extrude(name, s3d.rect(height, length, r=height / 2), thickness, both=True)
    s3d.at(bar, ry=90)
    return bar


def longitudinal_rail(name):
    ob = s3d.extrude(name, s3d.circle(30.0), 1640.0, both=True)
    s3d.hole(ob, 28.0)
    return s3d.at(ob, ry=90)
