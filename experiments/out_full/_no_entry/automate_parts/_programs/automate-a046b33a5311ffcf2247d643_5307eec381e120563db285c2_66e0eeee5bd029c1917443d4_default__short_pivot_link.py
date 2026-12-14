import math

import sand3d as s3d


def short_pivot_link_alone():
    b0 = short_pivot_link_body()
    return s3d.assembly("short_pivot_link_alone", b0)


def short_pivot_link_body():
    return s3d.group(
        "short_pivot_link_body",
        s3d.transform(short_pivot_link("short_pivot_link"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def short_pivot_link(name, length=461.64, width=38.1, thickness=19.05, bore_d=19.05, boss_d=38.55):
    end_x = -length / 2 + boss_d / 2
    bar_length = length - boss_d / 2
    bar_center = (end_x + length / 2) / 2
    bar = s3d.at(
        s3d.extrude("bar", s3d.rect(bar_length, width), thickness, both=True), x=bar_center
    )
    boss = s3d.at(s3d.extrude("round_end", s3d.circle(boss_d), thickness, both=True), x=end_x)
    link = s3d.join(bar, boss)
    s3d.hole(link, bore_d, on=[(-208.6, 0)])
    return link
