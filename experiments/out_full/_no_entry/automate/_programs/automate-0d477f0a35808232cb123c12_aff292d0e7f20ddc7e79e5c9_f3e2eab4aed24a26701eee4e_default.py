import sand3d as s3d


def drill_jig():
    fixed_jig_structure = fixed_jig_structure_body()
    front_clamp_arm = clamp_arm(fixed_jig_structure, "front_clamp_arm", x=-20.11, y=-20.51, z=49.21, rz=-137.44)
    rear_clamp_arm = clamp_arm(
        fixed_jig_structure, "rear_clamp_arm", x=20.31, y=19.91, z=39.69, rx=180, rz=43.92, piece_rx=180, piece_x=6.35
    )
    return s3d.assembly("drill_jig", fixed_jig_structure, front_clamp_arm, rear_clamp_arm)


def clamp_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=6.08, piece_rx=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_arm = s3d.at(clamp_arm_body(f"{name}", rx=piece_rx, x=piece_x), on=frame)
    s3d.joint(f"{name}_spin", clamp_arm, frame, kind="continuous")
    return clamp_arm


def fixed_jig_structure_body():
    drill_jig_base_piece = s3d.transform(drill_jig_base("drill_jig_base_piece"), x=0.1, y=-0.3, z=19.05)
    washer_piece = s3d.transform(washer("washer_piece"), x=0.1, y=-0.3, z=35.72)
    return s3d.group("fixed_jig_structure", drill_jig_base_piece, washer_piece)


def clamp_arm_body(name, x=6.08, rx=0):
    piece = s3d.transform(clamp_bar(f"{name}_piece"), x=x, y=0, z=-4.76, rx=rx)
    return s3d.group(name, piece)


def drill_jig_base(name, w=76.2, d=76.2, h=38.1):
    part = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(part, 38.35, depth=6.35, on=s3d.Frame((0, 0, h / 2)))
    s3d.hole(part, 30.48, depth=12.7, on=s3d.Frame((0, 0, 12.7)))
    s3d.hole(part, 12.7, depth=19.05, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    s3d.hole(part, 5.11, depth=19.05, on=s3d.Frame((20.21, 20.21, h / 2)))
    s3d.hole(part, 5.11, depth=19.05, on=s3d.Frame((-20.21, -20.21, h / 2)))
    s3d.hole(part, 5.08, depth=19.05, on=s3d.Frame((-28.57, 28.57, h / 2)))
    return part


def clamp_bar(
    name,
    length=38.1,
    width=12.7,
    height=12.7,
    end_chamfer=2.54,
    nose_chamfer=5.08,
    relief=1.59,
    bore_d=6.76,
    counterbore_d=11.11,
):
    x = length / 2
    y = width / 2
    z = height / 2
    outline = s3d.poly(
        [
            (-x, -y + end_chamfer),
            (-x + end_chamfer, -y),
            (x - nose_chamfer, -y),
            (x, -y + nose_chamfer),
            (x, y - nose_chamfer),
            (x - nose_chamfer, y),
            (-x + end_chamfer, y),
            (-x, y - end_chamfer),
        ]
    )
    bar = s3d.extrude(name, outline, height, both=True)
    bar = end_bevel(bar, length, width, height, nose_chamfer)
    bar = underside_relief(bar, length, width, height, relief)
    s3d.hole(bar, bore_d, on=(-width / 2, 0), cbore=(counterbore_d, height / 2))
    return bar


def end_bevel(bar, length, width, height, bevel):
    x = -length / 2
    z = height / 2
    profile = s3d.poly([(x, z - bevel), (x + bevel, z), (x, z)])
    tool = s3d.extrude("end_bevel", profile, width, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.cut(bar, tool)


def underside_relief(bar, length, width, height, depth):
    span = length / 2 + width / 2
    tool = s3d.box("underside_relief", span, width, depth)
    tool = s3d.at(tool, x=(width - length) / 4, z=-height / 2)
    return s3d.cut(bar, tool)


def washer(name):
    ob = s3d.extrude(name, s3d.circle(38.1), 7.94, both=True)
    s3d.hole(ob, 22.86)
    return s3d.at(ob)
