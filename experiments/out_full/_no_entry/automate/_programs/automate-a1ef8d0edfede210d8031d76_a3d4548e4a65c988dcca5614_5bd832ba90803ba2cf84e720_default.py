import sand3d as s3d


def hinged_door():
    part_b = part_b_body()
    part_a = spinning_body(part_b, "part_a_body", x=-469.92, y=2.4, z=1721.25)
    return s3d.assembly("hinged_door", part_b, part_a)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leaf = s3d.at(part_a_body(name), on=frame)
    s3d.joint(f"{name}_spin", leaf, frame, kind="continuous")
    return leaf


def part_b_body():
    part_b_piece = s3d.transform(part_b("part_b_piece"), x=-23.52, y=-89.12, z=1011.25, rz=-14.73)
    hinge_pin_1 = s3d.transform(hinge_pin("hinge_pin_1"), x=-469.92, y=2.4, z=281.25)
    hinge_pin_2 = s3d.transform(hinge_pin("hinge_pin_2"), x=-469.92, y=2.4, z=241.25)
    hinge_pin_3 = s3d.transform(hinge_pin("hinge_pin_3"), x=-469.92, y=2.4, z=1721.25)
    hinge_pin_4 = s3d.transform(hinge_pin("hinge_pin_4"), x=-469.92, y=2.4, z=1681.25)
    return s3d.group("part_b_body", part_b_piece, hinge_pin_1, hinge_pin_2, hinge_pin_3, hinge_pin_4)


def part_a_body(name):
    part_a_piece = s3d.transform(part_a(f"{name}_piece"), x=469.92, y=-2.27, z=-670, rz=-14.76)
    return s3d.group(name, part_a_piece)


def part_a(name, width=1065, depth=220, height=2102.5, flange=100, wall=10):
    front = portal_flange(name, width, height, flange, wall, height / 2)
    front = s3d.at(front, y=(depth - wall) / 2)
    rear = s3d.transform(s3d.copy(front), mirror="y")
    web = portal_flange("web", width - 2 * (flange - wall), height, wall, depth - 2 * wall, height / 2 - flange + wall)
    return s3d.join(front, rear, web)


def portal_flange(name, width, height, band, thickness, top):
    half = width / 2
    bottom = -height / 2
    outline = s3d.poly(
        [
            (-half, bottom),
            (-half, top),
            (half, top),
            (half, bottom),
            (half - band, bottom),
            (half - band, top - band),
            (-half + band, top - band),
            (-half + band, bottom),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)


def part_b(name, width=900, depth=80, height=2020):
    back = s3d.at(s3d.extrude("back", s3d.rect(width, depth / 4), height - 20, both=True), y=-3 * depth / 8, z=-10)
    core = s3d.at(s3d.extrude("core", s3d.rect(width - 40, depth * 3 / 4), height, both=True), y=depth / 8)
    s3d.join(core, back)
    return core


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 40.0, both=True))
