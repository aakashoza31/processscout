import math
import sand3d as s3d


def sliding_case():
    fixed_cover = fixed_cover_body()
    sliding_tray = tray(fixed_cover, "sliding_tray", x=29.28, y=2.4, z=4)
    return s3d.assembly("sliding_case", fixed_cover, sliding_tray)


def tray(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_tray = s3d.at(sliding_tray_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_tray, frame, kind="prismatic", range=(0, 2))
    return sliding_tray


def fixed_cover_body():
    piece = s3d.transform(case_cover("case_cover"), x=-2.1, y=0.1, z=13)
    return s3d.group("fixed_cover", piece)


def sliding_tray_body(name):
    piece = s3d.transform(case_tray(f"{name}_piece"), x=-27.13, y=-2.5, z=6)
    return s3d.group(name, piece)


def case_cover(
    name,
    length=65.92,
    width=27,
    height=18,
    thickness=2,
    wall_width=4.6,
    wall_inner=22.5,
    post_d=5,
    bore_d=3,
    post_depth=12,
    hole_x=15,
    hole_y=7.5,
    rim_radius=1,
    end_radius=15,
):
    lid = s3d.at(s3d.extrude(name, s3d.slot(length, width), thickness), z=height / 2 - thickness)
    lid = s3d.fillet(lid, rim_radius, edges="top")
    rail = end_wall(length / 2 - end_radius, end_radius, wall_inner, wall_width, height - thickness, -height / 2)
    lid = s3d.join(lid, rail, s3d.transform(s3d.copy(rail), mirror="x"))
    frames = s3d.ring(2, math.hypot(hole_x, hole_y), start=-math.degrees(math.atan2(hole_y, hole_x)))
    posts = s3d.at(s3d.cylinder("post", post_d, post_depth), on=frames, z=height / 2 - thickness - post_depth)
    lid = s3d.join(lid, posts)
    return screw_bores(lid, hole_x, hole_y, height / 2, bore_d, post_d + thickness, post_depth + thickness)


def end_wall(center, radius, inner, width, depth, bottom):
    wall = s3d.at(
        s3d.extrude("wall", s3d.rect(center + radius - inner, width), depth), x=(inner + center + radius) / 2, z=bottom
    )
    limit = s3d.at(s3d.cylinder("wall_curve", radius * 2, depth), x=center, z=bottom)
    return s3d.intersect(wall, limit)


def screw_bores(ob, x, y, top, diameter, countersink, depth):
    frames = s3d.ring(2, math.hypot(x, y), start=-math.degrees(math.atan2(y, x)), on=s3d.Frame((0, 0, top)))
    return s3d.hole(ob, diameter, on=frames, depth=depth, csk=(countersink, 90))


def case_tray(
    name,
    length=65.92,
    width=27,
    height=20,
    end_r=15,
    corner_r=5,
    floor=2,
    wall=2,
    opening=45,
    slot_width=5,
    boss_d=7,
    bore_d=4,
    boss_x=15,
    boss_y=7.5,
):
    outline = tray_outline(length, width, end_r, corner_r)
    tray = s3d.at(s3d.extrude(name, outline, height), z=-height / 2)
    tray = stepped_cavity(tray, opening, width, height, floor, wall, slot_width, length)
    return mounting_bosses(tray, boss_d, bore_d, boss_x, boss_y, height, floor, wall)


def tray_outline(length, width, radius, corner):
    cx = length / 2 - radius
    cy = width / 2 - corner
    dx = math.sqrt((radius - corner) ** 2 - cy**2)
    a = math.degrees(math.atan2(cy, dx))
    x = cx + dx
    return s3d.poly(
        [
            (-x, -width / 2),
            (x, -width / 2),
            s3d.arc((x, -cy), corner, 270, 360 - a),
            s3d.arc((cx, 0), radius, -a, a),
            s3d.arc((x, cy), corner, a, 90),
            (-x, width / 2),
            s3d.arc((-x, cy), corner, 90, 180 - a),
            s3d.arc((-cx, 0), radius, 180 - a, 180 + a),
            s3d.arc((-x, -cy), corner, 180 + a, 270),
        ]
    )


def stepped_cavity(tray, opening, width, height, floor, wall, slot_width, length):
    bottom = -height / 2 + floor
    upper = bottom + 2 * wall
    cavity = s3d.at(s3d.box("upper_cavity", opening, width - 2 * wall, height), z=upper)
    lower = s3d.at(s3d.box("lower_cavity", opening - wall, width - 3 * wall, height), z=bottom)
    gap = s3d.at(s3d.box("end_slots", length + wall, slot_width, height), z=bottom)
    return s3d.cut(tray, cavity, lower, gap)


def mounting_bosses(tray, diameter, bore, x, y, height, floor, wall):
    boss = s3d.at(s3d.cylinder("boss", diameter, 2 * wall), x=-x, y=y, z=-height / 2 + floor)
    other = s3d.transform(s3d.copy(boss), rz=180)
    tray = s3d.join(tray, boss, other)
    frames = s3d.ring(2, math.hypot(x, y), start=math.degrees(math.atan2(y, -x)))
    return s3d.hole(tray, bore, on=frames)
