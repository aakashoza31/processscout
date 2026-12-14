import math

import sand3d as s3d


def sliding_sleeve_alone():
    b0 = sliding_sleeve_body()
    return s3d.assembly("sliding_sleeve_alone", b0)


def sliding_sleeve_body():
    return s3d.group(
        "sliding_sleeve_body",
        s3d.transform(sliding_sleeve("sliding_sleeve"), x=0, y=0, z=15.24, rx=0, ry=0, rz=0),
    )


def sliding_sleeve(name, width=60.77, length=115.6, diameter=30.48):
    bore_d = diameter - 5.08
    tube_len = length - 14
    tube_x = -15.15
    tab_t = 7.16
    tube = s3d.extrude("tube", s3d.circle(diameter), tube_len, both=True)
    s3d.hole(tube, bore_d)
    tube = s3d.at(tube, x=tube_x, y=-7, rx=90)
    tab = s3d.extrude("tab", s3d.rect(width - 15.23, 14), tab_t, both=True)
    tab = s3d.at(tab, x=7.62, y=50.8, z=-tab_t / 2)
    s3d.join(tube, tab)
    return tube
