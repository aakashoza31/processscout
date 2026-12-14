import math

import sand3d as s3d


def cable_carrier_guide_alone():
    b0 = cable_carrier_guide_body()
    return s3d.assembly("cable_carrier_guide_alone", b0)


def cable_carrier_guide_body():
    return s3d.group(
        "cable_carrier_guide_body",
        s3d.transform(cable_carrier_guide("cable_carrier_guide"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def cable_carrier_guide(
    name,
    width=76.36,
    depth=30,
    height=40,
    wall=5,
    lip=2.5,
    hole_d=5.25,
    hook_angle=15,
    hook_y=-5.26,
):
    right = width / 2
    web = right - 4 * wall
    left = -right + lip
    low_center = -33.74
    inner_x = left + lip * math.cos(math.radians(hook_angle))
    inner_y = hook_y + lip * math.sin(math.radians(hook_angle))
    toe = inner_x + (-depth / 2 + wall - inner_y) / math.tan(math.radians(hook_angle - 90))
    outline = s3d.poly(
        [
            (low_center, -depth / 2),
            (web + wall, -depth / 2),
            (web + wall, depth / 2 - wall),
            (right, depth / 2 - wall),
            (right, depth / 2),
            (web, depth / 2),
            (web, -depth / 2 + wall),
            (toe, -depth / 2 + wall),
            (inner_x, inner_y),
            s3d.arc(center=(left, hook_y), r=lip, start=hook_angle, end=hook_angle + 180),
            (
                low_center - lip * math.cos(math.radians(hook_angle)),
                -depth / 2 + lip - lip * math.sin(math.radians(hook_angle)),
            ),
            s3d.arc(center=(low_center, -depth / 2 + lip), r=lip, start=180 + hook_angle, end=270),
        ]
    )
    part = s3d.extrude(name, outline, height, both=True)
    part = bottom_loop(part, right, depth, height, wall, lip)
    return mounting_bores(part, right - 2 * wall, depth, height, wall, hole_d)


def bottom_loop(part, right, depth, height, wall, lip):
    loop = s3d.extrude("bottom_loop", s3d.rect(4 * wall, depth, r=lip), wall)
    loop = s3d.at(loop, x=right - 2 * wall, z=-height / 2)
    s3d.pocket(
        loop,
        s3d.rect(3 * wall - lip, depth - wall - lip, r=lip),
        on=s3d.Frame((right - (3 * wall + lip) / 2, -lip / 2, -height / 2 + wall)),
        depth=wall,
    )
    return s3d.join(part, loop)


def mounting_bores(part, x, depth, height, wall, diameter):
    frames = s3d.grid(
        2, 1, height / 2, on=s3d.Frame((x, depth / 2, 0), normal=(0, 1, 0), up=(1, 0, 0))
    )
    return s3d.hole(part, diameter, on=frames, depth=wall)
