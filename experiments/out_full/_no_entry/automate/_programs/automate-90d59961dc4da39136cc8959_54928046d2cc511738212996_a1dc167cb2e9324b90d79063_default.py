import sand3d as s3d


def part_c_assembly():
    part_c = part_c_body()
    left_axle = sliding_spinning_axle(part_c, "left_axle", x=-80.07, y=0.01, z=196.67, ry=-90)
    right_axle = sliding_spinning_axle(part_c, "right_axle", x=79.47, y=0.01, z=196.91, ry=90, range=(-159.5, 0))
    left_handwheel = sliding_spinning_handwheel(
        part_c, "left_handwheel", x=-91.06, y=0.01, z=196.67, rx=-90, ry=-89.16, rz=90
    )
    right_handwheel = sliding_spinning_handwheel(right_axle, "right_handwheel", z=11.52, range=(-22.5, 0))
    return s3d.assembly("part_c_assembly", part_c, left_axle, right_axle, left_handwheel, right_handwheel)


def sliding_spinning_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-158.2, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(axle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", axle, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", axle, frame, kind="continuous")
    return axle


def sliding_spinning_handwheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-180.2, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handwheel = s3d.at(handwheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", handwheel, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", handwheel, frame, kind="continuous")
    return handwheel


def part_c_body():
    mounting_bracket_piece = s3d.transform(mounting_bracket("mounting_bracket"), x=-0.95, y=0.01, z=216.91)
    support_plate_piece = s3d.transform(support_plate("support_plate"), x=-0.9, y=0.01, z=63.53, rx=90)
    return s3d.group("part_c_body", mounting_bracket_piece, support_plate_piece)


def axle_body(name):
    axle_piece = s3d.transform(axle(f"{name}_piece"), rx=90)
    return s3d.group(name, axle_piece)


def handwheel_body(name):
    handwheel_piece = s3d.transform(handwheel(f"{name}_piece"), rx=90)
    return s3d.group(name, handwheel_piece)


def handwheel(name):
    ob = s3d.extrude(name, s3d.circle(100.0), 20.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, rx=90)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 42.0, both=True), rx=90)


def mounting_bracket(name, width=200.09, depth=50, height=179.75):
    x_left = -width / 2
    x_right = width / 2
    z_bottom = -height / 2
    z_top = height / 2
    web_left = -79.12
    web_right = 80.41
    lower_top = -70.07
    lower_web = -70.51
    upper_web = 30.51
    upper_bottom = 29.6
    outline = s3d.poly(
        [
            (x_left, z_bottom),
            (x_right, z_bottom),
            (x_right, lower_top),
            (web_right, lower_top),
            (web_right, upper_web),
            (x_right, upper_web),
            (x_right, z_top),
            (x_left, z_top),
            (x_left, upper_bottom),
            (web_left, upper_bottom),
            (web_left, lower_web),
            (x_left, lower_web),
        ]
    )
    body = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(body, rx=90)


def support_plate(name, length=200, width=127, height=42.45):
    half_w = width / 2
    half_h = height / 2
    profile = s3d.poly([(half_h, -half_w), (-half_h, half_w), (half_h, half_w)])
    plate = s3d.extrude(name, profile, length, both=True)
    return s3d.at(plate, ry=90)
