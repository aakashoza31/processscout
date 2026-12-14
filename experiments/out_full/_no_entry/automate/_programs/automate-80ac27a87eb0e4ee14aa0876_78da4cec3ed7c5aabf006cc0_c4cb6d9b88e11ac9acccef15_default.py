import sand3d as s3d


def pivoting_bar_assembly():
    fixed_arm = fixed_arm_body()
    swing_arm = arm(fixed_arm, "swing_arm", x=337, y=-98.5, z=12.5)
    return s3d.assembly("pivoting_bar_assembly", fixed_arm, swing_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swing_arm = s3d.at(swing_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swing_arm, frame, kind="continuous")
    return swing_arm


def fixed_arm_body():
    notched_bar_piece = s3d.transform(notched_bar("fixed_arm_piece"), x=0, y=1.5, z=12.5, rx=0, ry=0, rz=0)
    return s3d.group("fixed_arm", notched_bar_piece)


def swing_arm_body(name):
    narrow_bar_piece = s3d.transform(narrow_bar(f"{name}_piece"), x=-483.59, y=28.52, z=0, rx=0, ry=0, rz=0.18)
    return s3d.group(name, narrow_bar_piece)


def notched_bar(name, length=1500, width=200, thickness=25, left_step=100, notch_end=337, band=65):
    half_length = length / 2
    half_width = width / 2
    notch_start = -half_length + left_step
    notch_edge = -half_width + band
    outline = s3d.poly(
        [
            (-half_length, -half_width),
            (notch_start, -half_width),
            (notch_start, notch_edge),
            (notch_end, notch_edge),
            (notch_end, -half_width),
            (half_length, -half_width),
            (half_length, half_width),
            (-half_length, half_width),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def narrow_bar(name):
    return s3d.extrude(name, s3d.rect(967.0, 60.0), 25.0, both=True)
