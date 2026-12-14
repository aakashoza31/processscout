import math
import sand3d as s3d


def tubular_support_stand():
    main_post_support = main_post_support_body()
    socket_rail = rail(main_post_support, "socket_rail", x=-24.92, y=-30.92, z=76.04)
    opposite_post_support = support_post(socket_rail, "opposite_post_support", y=76.2, z=-1.17, rx=-180)
    frame_carriage = carriage(socket_rail, "frame_carriage", x=24.96, y=30.91, z=15.51, rx=-90)
    left_tube_junction = sliding_spinning_tube_junction(frame_carriage, "left_tube_junction")
    right_tube_junction = sliding_spinning_tube_junction(frame_carriage, "right_tube_junction", side=-1)
    return s3d.assembly(
        "tubular_support_stand",
        main_post_support,
        socket_rail,
        opposite_post_support,
        frame_carriage,
        left_tube_junction,
        right_tube_junction,
    )


def main_post_support_body():
    cap = s3d.transform(square_end_cap("square_end_cap_1"), x=-32.11, y=-38.11, z=111.04, rx=180)
    post = s3d.transform(hollow_support_post("hollow_support_post_2"), x=-32.11, y=-38.11, z=93.54)
    return s3d.group("main_post_support", cap, post)


def rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    socket_rail = s3d.at(socket_rail_body(name), on=frame)
    s3d.joint(f"{name}_slide", socket_rail, frame, kind="prismatic", range=(-9.2, 14.1))
    return socket_rail


def support_post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_post = s3d.at(opposite_post_support_body(name), on=frame)
    s3d.joint(f"{name}_slide", support_post, frame, kind="prismatic", range=(-3.6, 3.6))
    return support_post


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(frame_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-23.9, 23.9))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def sliding_spinning_tube_junction(parent, name, side=1):
    frame = s3d.local(parent, 0, 76.2, 108.25 * side, 0, 180 - 90 * side, 0)
    tube_junction = s3d.at(tube_junction_body(name), on=frame)
    s3d.joint(f"{name}_slide", tube_junction, frame, kind="prismatic", range=(-106.1, 106.1))
    s3d.joint(f"{name}_spin", tube_junction, frame, kind="continuous")
    return tube_junction


def socket_rail_body(name):
    piece = s3d.transform(socket_mounting_rail(f"{name}_piece"), x=-3.22, y=30.91, z=15.51, rz=-90)
    return s3d.group(name, piece)


def opposite_post_support_body(name):
    post = s3d.transform(hollow_support_post(f"{name}_hollow_support_post"), x=-7.19, y=7.19, z=-17.5, rx=180)
    cap = s3d.transform(square_end_cap(f"{name}_square_end_cap"), x=-7.19, y=7.19, z=-35, rz=90)
    return s3d.group(name, post, cap)


def frame_carriage_body(name):
    piece = s3d.transform(part_d(f"{name}_piece"), x=-0.02, y=38.1, z=-0.04, rx=90)
    return s3d.group(name, piece)


def tube_junction_body(name):
    piece = s3d.transform(tube_junction(f"{name}_piece"), x=7.42, y=-8.22, rz=180, rx=180)
    return s3d.group(name, piece)


def square_end_cap(name, width=26, depth=26, height=2, slot_width=1):
    lower_h = height / 2
    upper_h = height - lower_h
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(width, depth, r=width * 0.19), lower_h, both=True), z=-height / 2 + lower_h / 2
    )
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(width - 4, depth - 4, r=width * 0.17), upper_h, both=True),
        z=height / 2 - upper_h / 2,
    )
    s3d.join(lower, upper)
    slit_length = width / 2 - 1
    slit = s3d.at(
        s3d.extrude("slit", s3d.rect(slit_length, slot_width), upper_h + 0.02, both=True),
        x=-width / 2 + slit_length / 2,
        z=height / 2 - upper_h / 2,
    )
    s3d.cut(lower, slit)
    return lower


def tube_junction(name, w=48.66, d=47.06, h=63.5, bore=22.33, flat=29.94, cx=7.42, cy=8.22, bevel=1.27):
    radius = flat / math.sqrt(3)
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), h, both=True), x=cx, y=cy)
    xarm = s3d.at(s3d.extrude("x_socket", s3d.polygon(6, radius * 2), w / 2 + cx), ry=90, x=-w / 2, y=cy)
    yarm = s3d.at(s3d.extrude("y_socket", s3d.polygon(6, radius * 2), d / 2 + cy), rx=90, x=cx, y=cy)
    body = s3d.join(body, xarm, yarm)
    return socket_bores(body, bore, cx, cy, h, w, d, bevel)


def socket_bores(body, diameter, x, y, height, width, depth, bevel):
    s3d.hole(body, diameter, on=s3d.Frame((x, y, height / 2)), csk=(diameter + bevel * 2, 90))
    s3d.hole(body, diameter, on=s3d.Frame((x, y, -height / 2), (0, 0, -1)), depth=bevel, csk=(diameter + bevel * 2, 90))
    s3d.hole(
        body,
        diameter,
        on=s3d.Frame((-width / 2, y, 0), (-1, 0, 0)),
        depth=width / 2 + x,
        csk=(diameter + bevel * 2, 90),
    )
    s3d.hole(
        body,
        diameter,
        on=s3d.Frame((x, -depth / 2, 0), (0, -1, 0)),
        depth=depth / 2 + y,
        csk=(diameter + bevel * 2, 90),
    )
    return body


def hollow_support_post(name, width=26, depth=26, height=35, bore_d=2.5):
    wall = 2
    outer_radius = 5
    inner_radius = outer_radius - wall
    floor = wall
    post = s3d.extrude(name, s3d.rect(width, depth, r=outer_radius), height, both=True)
    s3d.pocket(
        post, s3d.rect(width - 2 * wall, depth - 2 * wall, r=inner_radius), depth=height - floor, on=post.face("top")
    )
    s3d.hole(post, bore_d, depth=floor, on=post.face("bottom"))
    return post


def part_d(name, width=275.71, depth=238.81, height=98.43, rod_d=22.23):
    radius = (width - 2 * rod_d / math.sqrt(3)) / 2
    half_depth = (depth - rod_d) / 2
    half_height = (height - rod_d) / 2
    base_path = s3d.poly(
        [
            (-radius / 2, -half_depth),
            (radius / 2, -half_depth),
            (radius, 0),
            (radius / 2, half_depth),
            (-radius / 2, half_depth),
            (-radius, 0),
        ]
    )
    base = s3d.at(s3d.wire(name, base_path, rod_d, closed=True), z=-half_height)
    upright = rectangular_frame(half_depth, half_height, rod_d)
    return s3d.join(base, upright)


def rectangular_frame(half_span, half_height, rod_d):
    return s3d.wire(
        "upright",
        [
            (0, -half_span, -half_height),
            (0, half_span, -half_height),
            (0, half_span, half_height),
            (0, -half_span, half_height),
        ],
        rod_d,
        closed=True,
    )


def socket_mounting_rail(
    name,
    length=106.4,
    width=38.13,
    height=12.7,
    wall=2,
    corner_d=15.82,
    corner_pitch=14.38,
    socket_pitch=76.2,
    front_corner_y=-11.16,
    spine_start=9.13,
    groove_d=22.23,
    groove_y=28.18,
    slot_length=10.16,
    slot_y=12.94,
):
    spine_depth = width / 2 - spine_start
    rail = s3d.at(s3d.extrude(name, s3d.rect(length, spine_depth), height, both=True), y=spine_start + spine_depth / 2)
    rail = longitudinal_groove(rail, length, groove_d, groove_y)
    rim = socket_rim("socket_rim", corner_pitch + corner_d, wall, corner_d / 2, height)
    left = s3d.at(rim, x=-socket_pitch / 2, y=front_corner_y + corner_pitch / 2)
    right = s3d.transform(s3d.copy(left), mirror="x")
    rail = s3d.join(rail, left, right)
    return mounting_slots(rail, slot_length, wall, socket_pitch / 2, slot_y, height)


def socket_rim(name, size, wall, radius, height):
    outer = s3d.extrude(name, s3d.rect(size, size, r=radius), height, both=True)
    return s3d.pocket(
        outer, s3d.rect(size - 2 * wall, size - 2 * wall, r=radius - wall), depth=height, on=outer.face("top")
    )


def longitudinal_groove(rail, length, diameter, y):
    return s3d.hole(rail, diameter, on=s3d.Frame(origin=(-length / 2, y, 0), normal=(-1, 0, 0)))


def mounting_slots(rail, length, width, pitch, y, height):
    frames = s3d.grid(3, 1, pitch, on=s3d.Frame(origin=(0, y, height / 2)))
    return s3d.pocket(rail, s3d.rect(length, width), depth=height, on=frames)
