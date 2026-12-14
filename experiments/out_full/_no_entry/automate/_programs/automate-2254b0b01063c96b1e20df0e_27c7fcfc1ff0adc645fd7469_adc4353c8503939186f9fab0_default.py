import math
import sand3d as s3d


def folding_hand_truck():
    platform = platform_body()
    folding_handle = handle(platform, "folding_handle", x=49.96, y=355.08, z=38.44, rx=-90, ry=1.48, rz=90)
    return s3d.assembly("folding_hand_truck", platform, folding_handle)


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_handle = s3d.at(folding_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_handle, frame, kind="continuous")
    return folding_handle


def platform_body():
    hinge_pin_piece = s3d.transform(hinge_pin("hinge_pin_piece"), x=-0.04, y=355.08, z=38.44, rz=90)
    pivot_bushing_1 = s3d.transform(pivot_bushing("pivot_bushing_1"), x=-51.54, y=355.08, z=38.44, ry=1.48, rz=90)
    part_d_piece = s3d.transform(part_d("part_d_piece"), x=-0.04, y=0.02, z=33.1, rx=-1.48)
    pivot_bushing_3 = s3d.transform(pivot_bushing("pivot_bushing_3"), x=-30.54, y=355.08, z=38.44, ry=1.48, rz=90)
    pivot_bushing_4 = s3d.transform(pivot_bushing("pivot_bushing_4"), x=51.46, y=355.08, z=38.44, ry=1.48, rz=90)
    return s3d.group("platform", hinge_pin_piece, pivot_bushing_1, part_d_piece, pivot_bushing_3, pivot_bushing_4)


def folding_handle_body(name):
    part_b_piece = s3d.transform(part_b(f"{name}_part_b"), y=-240, z=50, ry=90, rz=-90)
    pivot_bushing_piece = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), z=19.5, rx=90)
    return s3d.group(name, part_b_piece, pivot_bushing_piece)


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 116.0, both=True), rx=90)


def part_b(name, width=102, depth=20, height=500):
    wall = depth / 10
    post_w = width / 5
    span = width - post_w
    rung_h = height / 25
    rung_z = height * 0.4
    post_x = (width - post_w) / 2
    post = s3d.extrude("post", s3d.rect(post_w, depth), height, both=True)
    inner = s3d.extrude("post_void", s3d.rect(post_w - 2 * wall, depth - 2 * wall), height + 2, both=True)
    s3d.cut(post, inner)
    left = s3d.at(s3d.copy(post), x=-post_x)
    right = s3d.at(s3d.copy(post), x=post_x)
    rung = s3d.extrude("rung", s3d.rect(span, depth), rung_h, both=True)
    rung_inner = s3d.extrude("rung_void", s3d.rect(span - 2 * wall, depth - 2 * wall), rung_h + 2, both=True)
    s3d.cut(rung, rung_inner)
    lower = s3d.at(s3d.copy(rung), z=-rung_z)
    upper = s3d.at(rung, z=rung_z)
    return s3d.join(left, right, lower, upper)


def pivot_bushing(name):
    ob = s3d.extrude(name, s3d.circle(12.0), 1.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob, rx=90)


def part_d(
    name,
    width=520,
    length=815.4,
    height=45,
    tube=20,
    wall=2,
    radius=50,
    rail_pitch=183.34,
    cross_y=354.8,
    shoulder_y=90.3,
    slope=35,
    tab_pitch=28,
):
    x = width / 2 - tube / 2
    bottom = -405.2 + tube / 2
    bend_y = bottom + radius
    level = -height / 2 + tube / 2
    angle = math.radians(slope)
    tip_y = bottom - tube / 2 + length - tube / 2 * math.sin(angle)
    start_x = x - radius + radius * math.cos(angle)
    start_y = shoulder_y + radius * math.sin(angle)
    tip_x = start_x - (tip_y - start_y) * math.tan(angle)
    left = straight_tube(name, (-x, bend_y, level), (-x, shoulder_y, level), tube, wall)
    elbow = curved_tube("bottom_bend", radius, tube, wall, 90)
    s3d.at(elbow, x=-x + radius, y=bend_y, z=level, rz=180)
    left = s3d.join(left, elbow)
    shoulder = curved_tube("shoulder", radius, tube, wall, slope)
    s3d.at(shoulder, x=x - radius, y=shoulder_y, z=level)
    shoulder = s3d.transform(shoulder, mirror="x")
    diagonal = straight_tube("diagonal", (-start_x, start_y, level), (-tip_x, tip_y, level), tube, wall)
    left = s3d.join(left, shoulder, diagonal)
    right = s3d.transform(s3d.copy(left), mirror="x")
    base = straight_tube("bottom", (-x + radius, bottom, level), (x - radius, bottom, level), tube, wall)
    frame = s3d.join(left, right, base)
    rail = straight_tube("rail", (-rail_pitch / 2, bottom, level), (-rail_pitch / 2, cross_y, level), tube, wall)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    cross = straight_tube("cross", (-rail_pitch / 2, cross_y, level), (rail_pitch / 2, cross_y, level), tube, wall)
    tabs = mounting_ears(tube, wall, height, cross_y, tab_pitch)
    return s3d.join(frame, rail, twin, cross, tabs)


def mounting_ears(tube, wall, height, y, pitch):
    ear = s3d.extrude("ear", s3d.rect(2 * wall, tube), height - tube)
    s3d.at(ear, x=pitch, y=y, z=-height / 2 + tube)
    s3d.hole(ear, 2 * wall, on=s3d.bbox(ear, "+X").move(y=(height - tube) / 2), depth=2 * wall)
    second = s3d.transform(s3d.copy(ear), x=pitch)
    pair = s3d.join(ear, second)
    return s3d.join(pair, s3d.transform(s3d.copy(pair), mirror="x"))


def straight_tube(name, start, end, size, wall):
    dx, dy, dz = (end[i] - start[i] for i in range(3))
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    tube = s3d.extrude(name, s3d.rect(size, size, r=2 * wall), length)
    s3d.pocket(tube, s3d.rect(size - 2 * wall, size - 2 * wall, r=wall))
    return s3d.at(tube, x=start[0], y=start[1], z=start[2], rx=90, rz=math.degrees(math.atan2(dy, dx)) + 90)


def curved_tube(name, radius, size, wall, angle):
    outer = s3d.revolve(
        name,
        [
            (radius - size / 2, -size / 2),
            (radius + size / 2, -size / 2),
            (radius + size / 2, size / 2),
            (radius - size / 2, size / 2),
        ],
        angle=angle,
    )
    inner = s3d.revolve(
        "inside",
        [
            (radius - size / 2 + wall, -size / 2 + wall),
            (radius + size / 2 - wall, -size / 2 + wall),
            (radius + size / 2 - wall, size / 2 - wall),
            (radius - size / 2 + wall, size / 2 - wall),
        ],
        angle=angle,
    )
    return s3d.cut(outer, inner)
