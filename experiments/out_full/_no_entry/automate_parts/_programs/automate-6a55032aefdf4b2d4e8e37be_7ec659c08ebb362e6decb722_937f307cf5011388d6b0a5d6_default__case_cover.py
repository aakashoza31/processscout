import math

import sand3d as s3d


def case_cover_alone():
    b0 = case_cover_body()
    return s3d.assembly("case_cover_alone", b0)


def case_cover_body():
    return s3d.group(
        "case_cover_body",
        s3d.transform(case_cover("case_cover"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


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
    rail = end_wall(
        length / 2 - end_radius, end_radius, wall_inner, wall_width, height - thickness, -height / 2
    )
    lid = s3d.join(lid, rail, s3d.transform(s3d.copy(rail), mirror="x"))
    frames = s3d.ring(
        2, math.hypot(hole_x, hole_y), start=-math.degrees(math.atan2(hole_y, hole_x))
    )
    posts = s3d.at(
        s3d.cylinder("post", post_d, post_depth), on=frames, z=height / 2 - thickness - post_depth
    )
    lid = s3d.join(lid, posts)
    return screw_bores(
        lid, hole_x, hole_y, height / 2, bore_d, post_d + thickness, post_depth + thickness
    )


def end_wall(center, radius, inner, width, depth, bottom):
    wall = s3d.at(
        s3d.extrude("wall", s3d.rect(center + radius - inner, width), depth),
        x=(inner + center + radius) / 2,
        z=bottom,
    )
    limit = s3d.at(s3d.cylinder("wall_curve", radius * 2, depth), x=center, z=bottom)
    return s3d.intersect(wall, limit)


def screw_bores(ob, x, y, top, diameter, countersink, depth):
    frames = s3d.ring(
        2, math.hypot(x, y), start=-math.degrees(math.atan2(y, x)), on=s3d.Frame((0, 0, top))
    )
    return s3d.hole(ob, diameter, on=frames, depth=depth, csk=(countersink, 90))
