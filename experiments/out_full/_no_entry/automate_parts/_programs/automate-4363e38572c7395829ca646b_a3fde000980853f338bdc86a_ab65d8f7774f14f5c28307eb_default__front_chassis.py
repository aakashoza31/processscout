import math

import sand3d as s3d


def front_chassis_alone():
    b0 = front_chassis_body()
    return s3d.assembly("front_chassis_alone", b0)


def front_chassis_body():
    return s3d.group(
        "front_chassis_body",
        s3d.transform(front_chassis("front_chassis"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def front_chassis(
    name,
    w=149.12,
    d=71.9,
    h=30,
    t=5,
    boss_x=65,
    boss_y=-0.95,
    boss_d=15,
    bore_d=11,
    channel_w=40,
    channel_d=14,
    wall=1.9,
    end_radius=10,
):
    end = w / 2 - 3.11
    center = end - end_radius
    arc_x = center + end_radius * math.cos(math.radians(20))
    arc_y = end_radius * math.sin(math.radians(20))
    outline = s3d.poly(
        [
            (-channel_w, -d / 2),
            (channel_w, -d / 2),
            (end - 3, -d / 4),
            (arc_x, boss_y - arc_y),
            s3d.arc(center=(center, boss_y), r=end_radius, start=-20, end=20),
            (end - 3, d / 4),
            (channel_w, d / 2 - wall),
            (-channel_w, d / 2 - wall),
            (-end + 3, d / 4),
            (-arc_x, boss_y + arc_y),
            s3d.arc(center=(-center, boss_y), r=end_radius, start=160, end=200),
            (-end + 3, -d / 4),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    bosses = s3d.at(
        s3d.cone("foot", boss_d + 2 * t, t, d2=boss_d),
        on=s3d.grid(2, 1, 2 * boss_x).move(y=boss_y, z=-h / 2 + t),
    )
    necks = s3d.at(
        s3d.cylinder("neck", boss_d, h / 2 - t + 3),
        on=s3d.grid(2, 1, 2 * boss_x).move(y=boss_y, z=-t),
    )
    s3d.join(base, bosses, necks)
    limit = s3d.at(s3d.extrude("outline_limit", outline, h), z=-h / 2)
    s3d.intersect(base, limit)
    s3d.hole(base, bore_d, on=s3d.grid(2, 1, 2 * boss_x, on=s3d.Frame((0, boss_y, 8))), depth=16)
    base = rear_channel(base, channel_w, channel_d, wall, d, h, t)
    return mounting_holes(base, 25, 30, 3, boss_y - t)


def rear_channel(base, w, depth, wall, d, h, t):
    rear = s3d.at(
        s3d.extrude("channel", s3d.rect(w, depth), h - t), y=d / 2 - depth / 2, z=-h / 2 + t
    )
    s3d.pocket(
        rear, s3d.rect(w + 2 * wall, depth - 2 * wall), depth=h / 2 - t, on=s3d.bbox(rear, "+Z")
    )
    s3d.hole(rear, 3, on=s3d.Frame((0, d / 2, 0), normal=(0, 1, 0)), depth=depth)
    return s3d.join(base, rear)


def mounting_holes(base, px, py, diam, y):
    return s3d.hole(base, diam, on=s3d.grid(2, 2, px, py).move(y=y))
