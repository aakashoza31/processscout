import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=250, rx=0, ry=0, rz=0),
    )


def part_b(name, width=102, depth=20, height=500):
    wall = depth / 10
    post_w = width / 5
    span = width - post_w
    rung_h = height / 25
    rung_z = height * 0.4
    post_x = (width - post_w) / 2
    post = s3d.extrude("post", s3d.rect(post_w, depth), height, both=True)
    inner = s3d.extrude(
        "post_void", s3d.rect(post_w - 2 * wall, depth - 2 * wall), height + 2, both=True
    )
    s3d.cut(post, inner)
    left = s3d.at(s3d.copy(post), x=-post_x)
    right = s3d.at(s3d.copy(post), x=post_x)
    rung = s3d.extrude("rung", s3d.rect(span, depth), rung_h, both=True)
    rung_inner = s3d.extrude(
        "rung_void", s3d.rect(span - 2 * wall, depth - 2 * wall), rung_h + 2, both=True
    )
    s3d.cut(rung, rung_inner)
    lower = s3d.at(s3d.copy(rung), z=-rung_z)
    upper = s3d.at(rung, z=rung_z)
    result = s3d.join(left, right, lower, upper)
    return result
