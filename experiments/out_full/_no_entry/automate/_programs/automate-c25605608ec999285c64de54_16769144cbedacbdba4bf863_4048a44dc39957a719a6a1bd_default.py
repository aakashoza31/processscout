import sand3d as s3d


def clamping_fixture():
    part_d = part_d_body()
    square_carriage = carriage(part_d, "square_carriage", x=41.25, y=0.03, z=76.2, rx=180)
    wedge_carriage = sliding_carriage(part_d, "wedge_carriage", x=-0.02, y=-4.2, z=103.43)
    plunger_carriage = sliding_carriage_(part_d, "plunger_carriage", x=-41.3, y=0.03, z=103.43)
    return s3d.assembly("clamping_fixture", part_d, square_carriage, wedge_carriage, plunger_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    square_carriage = s3d.at(square_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", square_carriage, frame, kind="prismatic", range=(0, 27.2))


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wedge_carriage = s3d.at(wedge_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", wedge_carriage, frame, kind="prismatic", range=(-27.2, 0))


def sliding_carriage_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger_carriage = s3d.at(plunger_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", plunger_carriage, frame, kind="prismatic", range=(-27.2, 0))


def part_d_body():
    left_support_piece = s3d.transform(left_support("part_d_body_left_support"), x=-73.05, y=0.03, z=50.8)
    fixture_base_piece = s3d.transform(fixture_base("part_d_body_fixture_base"), x=-0.02, y=0.03, z=66.67)
    right_support_piece = s3d.transform(right_support("part_d_body_right_support"), x=73, y=0.03, z=50.8)
    return s3d.group("part_d_body", left_support_piece, fixture_base_piece, right_support_piece)


def square_carriage_body(name):
    square_carriage_piece = s3d.transform(square_slider(f"{name}_piece"), x=0, y=0, z=10.87)
    return s3d.group(name, square_carriage_piece)


def wedge_carriage_body(name):
    wedge_carriage_piece = s3d.transform(wedge_slider(f"{name}_piece"), x=0, y=4.23, z=-38.1)
    return s3d.group(name, wedge_carriage_piece)


def plunger_carriage_body(name):
    plunger_carriage_piece = s3d.transform(round_plunger(f"{name}_piece"), x=0, y=0, z=-38.1)
    return s3d.group(name, plunger_carriage_piece)


def square_slider(name):
    return s3d.extrude(name, s3d.rect(25.4, 25.4), 76.2, both=True)


def wedge_slider(name, width=29.33, depth=25.4, length=76.2):
    profile = s3d.poly([(-width / 2, -depth / 2), (width / 2, -depth / 2), (0, depth / 2)])
    body = s3d.extrude(name, profile, length)
    return s3d.at(body, z=-length / 2)


def left_support(name, width=19.05, depth=76.2, height=101.6):
    upper_h = height / 4
    lower_h = height * 9 / 16
    web_h = height * 3 / 16
    upper = s3d.at(s3d.extrude(name + " upper", s3d.rect(width, depth), upper_h, both=True), z=height * 3 / 8)
    lower = s3d.at(s3d.extrude(name + " lower", s3d.rect(width, depth), lower_h, both=True), z=-height * 7 / 32)
    web = s3d.at(
        s3d.extrude(name + " web", s3d.rect(width / 2, depth), web_h, both=True), x=-width / 4, z=height * 5 / 32
    )
    return s3d.join(upper, lower, web)


def fixture_base(name, w=146.05, d=76.2, t=19.05, bore_d=25.4, pitch=41.28, opening=25.4):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=(-pitch, 0))
    square = s3d.at(s3d.extrude("square_tool", s3d.rect(opening, opening), t + 2, both=True), x=pitch)
    tri_profile = s3d.poly([(0, opening * 0.577), (-opening / 2, -opening * 0.289), (opening / 2, -opening * 0.289)])
    triangle = s3d.at(s3d.extrude("triangle_tool", tri_profile, t + 2, both=True))
    s3d.cut(plate, square, triangle)
    return plate


def round_plunger(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 76.2, both=True))


def right_support(name, width=19.05, depth=76.2, height=101.6):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    return side_rebate(body, width, depth, height / 4)


def side_rebate(body, width, depth, upper_z):
    face = s3d.Frame(origin=(-width / 2, 0, upper_z - width / 2), normal=(-1, 0, 0))
    return s3d.pocket(body, s3d.rect(depth, width), depth=width / 2, on=face)
