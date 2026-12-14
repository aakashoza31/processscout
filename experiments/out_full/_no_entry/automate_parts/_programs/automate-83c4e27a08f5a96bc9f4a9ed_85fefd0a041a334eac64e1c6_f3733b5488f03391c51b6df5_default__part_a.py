import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=850, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    length=4500,
    depth=1575,
    height=1700,
    wall=50,
    setback=75,
    casing_length=3500,
    step_x=675,
    leg_x=1034.98,
):
    left = -length / 2
    right = length / 2
    front = -depth / 2
    back = depth / 2
    end = left + casing_length
    roof = height / 2 - 2 * wall
    plan = s3d.poly(
        [
            (left, front),
            (step_x, front),
            (step_x, front + setback),
            (right, front + setback),
            (right, back),
            (left, back),
        ]
    )
    base = s3d.extrude(name, plan, wall)
    lid_plan = s3d.poly(
        [
            (left, front),
            (step_x, front),
            (step_x, front + setback),
            (end, front + setback),
            (end, back),
            (left, back),
        ]
    )
    lid = s3d.at(s3d.extrude("roof", lid_plan, wall), z=roof - wall)
    rear = panel("closed_end", wall, depth, roof, left + wall / 2, 0, roof / 2)
    far = panel(
        "side", casing_length, wall, roof, left + casing_length / 2, back - wall / 2, roof / 2
    )
    near = panel(
        "side",
        step_x - left,
        wall + setback,
        roof,
        (left + step_x) / 2,
        front + (wall + setback) / 2,
        roof / 2,
    )
    short = panel(
        "side_step",
        end - step_x,
        wall,
        roof,
        (step_x + end) / 2,
        front + setback + wall / 2,
        roof / 2,
    )
    divider = panel(
        "partition", casing_length, wall, roof, left + casing_length / 2, setback / 2, roof / 2
    )
    base = s3d.join(base, lid, rear, far, near, short, divider)
    stand_front = front + setback
    stand_depth = back - stand_front
    leg_height = height / 2
    center_y = (stand_front + back) / 2
    end_frames = s3d.grid(
        2, 2, length - wall, stand_depth - wall, on=s3d.Frame((0, center_y, -leg_height))
    )
    legs = s3d.at(s3d.extrude("legs", s3d.rect(wall, wall), leg_height), on=end_frames)
    middle = s3d.at(
        s3d.extrude("middle_legs", s3d.rect(wall, wall), leg_height),
        on=s3d.grid(1, 2, 0, stand_depth - wall, on=s3d.Frame((leg_x, center_y, -leg_height))),
    )
    rail_z = -leg_height + 4 * wall + wall / 2
    long = s3d.at(
        s3d.extrude("lower_long", s3d.rect(length, wall), wall, both=True),
        on=s3d.grid(1, 2, 0, stand_depth - wall, on=s3d.Frame((0, center_y, rail_z))),
    )
    cross = s3d.at(
        s3d.extrude("lower_cross", s3d.rect(wall, stand_depth), wall, both=True),
        on=s3d.grid(2, 1, length - wall, 0, on=s3d.Frame((0, center_y, rail_z))),
    )
    mid_cross = panel("middle_cross", wall, stand_depth, wall, leg_x, center_y, rail_z)
    rim = s3d.at(
        s3d.extrude("tray_rim", s3d.rect(right - end, wall / 2), wall),
        on=s3d.grid(
            1, 2, 0, stand_depth - wall / 2, on=s3d.Frame(((end + right) / 2, center_y, wall))
        ),
    )
    tip = panel("tray_end", wall / 2, stand_depth, wall, right - wall / 4, center_y, wall * 1.5)
    handle = tray_handle(end, right, setback / 2, wall)
    fitting = s3d.at(
        s3d.extrude("roof_fitting", s3d.circle(2 * wall), 2 * wall, both=True),
        x=end - 2 * wall,
        y=stand_front + 2 * wall,
        z=roof + wall,
        rx=90,
    )
    return s3d.join(base, legs, middle, long, cross, mid_cross, rim, tip, handle, fitting)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)


def tray_handle(start, end, y, t):
    span = (end - start) / 2 + t
    x = end - span / 2
    posts = s3d.at(
        s3d.extrude("handle_posts", s3d.rect(t / 2, t / 2), 4 * t),
        on=s3d.grid(2, 1, span - t / 2, 0, on=s3d.Frame((x, y, t))),
    )
    bar = panel("handle_bar", span, t / 2, t / 2, x, y, 5 * t - t / 4)
    return s3d.join(bar, posts)
