import math

import sand3d as s3d


def crank_link_alone():
    b0 = crank_link_body()
    return s3d.assembly("crank_link_alone", b0)


def crank_link_body():
    return s3d.group(
        "crank_link_body",
        s3d.transform(crank_link("crank_link"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def crank_link(
    name,
    length=47.5,
    width=20,
    thickness=8,
    small_d=15,
    boss_depth=3,
    large_bore=15.5,
    small_bore=8.5,
    counterbore=12.5,
    lip=1.5,
):
    left_x = (width - length) / 2
    right_x = (length - small_d) / 2
    span = right_x - left_x
    upper_height = thickness - boss_depth
    angle = math.degrees(math.acos((width - small_d) / (2 * span)))
    outline = s3d.poly(
        [
            s3d.arc(center=(left_x, 0), r=width / 2, start=angle, end=360 - angle),
            s3d.arc(center=(right_x, 0), r=small_d / 2, start=-angle, end=angle),
        ]
    )
    link = s3d.at(s3d.extrude(name, outline, upper_height), z=-thickness / 2 + boss_depth)
    boss = s3d.at(s3d.cylinder("boss", width, boss_depth), x=left_x, z=-thickness / 2)
    link = s3d.join(link, boss)
    link = stepped_bores(
        link,
        left_x,
        right_x,
        large_bore,
        small_bore,
        counterbore,
        upper_height - lip,
        -thickness / 2 + boss_depth,
    )
    return link


def stepped_bores(link, left_x, right_x, large_d, small_d, counter_d, counter_depth, underside):
    link = s3d.hole(link, large_d, on=(left_x, 0))
    link = s3d.hole(link, small_d, on=(right_x, 0))
    return s3d.hole(
        link,
        counter_d,
        depth=counter_depth,
        on=s3d.Frame((right_x, 0, underside), normal=(0, 0, -1)),
    )
