import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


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
    diagonal = straight_tube(
        "diagonal", (-start_x, start_y, level), (-tip_x, tip_y, level), tube, wall
    )
    left = s3d.join(left, shoulder, diagonal)
    right = s3d.transform(s3d.copy(left), mirror="x")
    base = straight_tube(
        "bottom", (-x + radius, bottom, level), (x - radius, bottom, level), tube, wall
    )
    frame = s3d.join(left, right, base)
    rail = straight_tube(
        "rail", (-rail_pitch / 2, bottom, level), (-rail_pitch / 2, cross_y, level), tube, wall
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    cross = straight_tube(
        "cross", (-rail_pitch / 2, cross_y, level), (rail_pitch / 2, cross_y, level), tube, wall
    )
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
    return s3d.at(
        tube, x=start[0], y=start[1], z=start[2], rx=90, rz=math.degrees(math.atan2(dy, dx)) + 90
    )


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
