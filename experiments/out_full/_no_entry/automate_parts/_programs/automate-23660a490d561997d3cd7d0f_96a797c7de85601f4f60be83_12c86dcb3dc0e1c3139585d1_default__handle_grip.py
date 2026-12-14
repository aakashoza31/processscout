import math

import sand3d as s3d


def handle_grip_alone():
    b0 = handle_grip_body()
    return s3d.assembly("handle_grip_alone", b0)


def handle_grip_body():
    return s3d.group(
        "handle_grip_body",
        s3d.transform(handle_grip("handle_grip"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def handle_grip(
    name, length=68.92, depth=25.05, diameter=10, wall=0.9, root_x=-38.11, tip_wall=3, oval=0.9
):
    tip_x = root_x + length - diameter / 2
    tip_y = depth / 2 - diameter * 0.7
    grip = rounded_tube(
        name, grip_path(root_x, tip_x, tip_y, depth, diameter, oval), diameter, tip_x, tip_y / oval
    )
    inner_x = tip_x - tip_wall + wall
    inner = rounded_tube(
        "cavity",
        grip_path(root_x, inner_x, tip_y, depth, diameter, oval),
        diameter - 2 * wall,
        inner_x,
        tip_y / oval,
    )
    grip = s3d.cut(grip, inner)
    grip = s3d.scale(grip, (1, oval, 1))
    return s3d.split(grip, s3d.Frame((root_x, 0, 0), normal=(1, 0, 0)), keep="above")


def grip_path(root_x, tip_x, tip_y, depth, diameter, oval):
    return s3d.spline(
        [
            (root_x - diameter, -depth / 2 / oval, 0),
            (root_x, (-depth / 2 + diameter * 0.45) / oval, 0),
            (root_x / 2, 0.5 / oval, 0),
            (0, (depth / 2 - diameter * 0.55) / oval, 0),
            (tip_x / 2, (depth / 2 - diameter * 0.45) / oval, 0),
            (tip_x, tip_y / oval, 0),
        ]
    )


def rounded_tube(name, path, diameter, x, y):
    tube = s3d.wire(name, path, diameter)
    cap = s3d.at(s3d.sphere("rounded_tip", diameter), x=x, y=y, z=-diameter / 2)
    return s3d.join(tube, cap)
