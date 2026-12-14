import math

import sand3d as s3d


def tommy_bar_alone():
    b0 = tommy_bar_body()
    return s3d.assembly("tommy_bar_alone", b0)


def tommy_bar_body():
    return s3d.group(
        "tommy_bar_body",
        s3d.transform(tommy_bar("tommy_bar"), x=0, y=0, z=17.18, rx=0, ry=0, rz=0),
    )


def tommy_bar(name, w=76.2, length=172.72, h=34.37):
    bar = s3d.extrude(name, s3d.circle(31.75), 31.75, both=True)
    bar = s3d.at(bar, x=22.23, ry=90)
    rod = s3d.extrude("rod", s3d.circle(8.89), 51.82, both=True)
    rod = s3d.at(rod, x=22.23, rx=90)
    rods = s3d.at(rod, on=s3d.grid(1, 2, 0, 82.3))
    balls = s3d.at(s3d.sphere("ball", 20.32), x=22.23, y=76.2, z=-10.16)
    ball_pair = s3d.transform(s3d.copy(balls), mirror="y")
    stem = s3d.extrude("stem", s3d.circle(12.7), 44.45, both=True)
    stem = s3d.at(stem, x=-15.87, ry=90)
    s3d.join(bar, rods, balls, ball_pair, stem)
    return bar
