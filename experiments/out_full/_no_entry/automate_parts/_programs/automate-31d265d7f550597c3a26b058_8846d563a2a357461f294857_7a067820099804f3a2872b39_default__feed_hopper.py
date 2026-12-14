import math

import sand3d as s3d


def feed_hopper_alone():
    b0 = feed_hopper_body()
    return s3d.assembly("feed_hopper_alone", b0)


def feed_hopper_body():
    return s3d.group(
        "feed_hopper_body",
        s3d.transform(feed_hopper("feed_hopper"), x=0, y=0, z=100.25, rx=0, ry=0, rz=0),
    )


def feed_hopper(name, height=200.5, width=142.59, depth=144.06, wall=1.5, slope=10):
    inset = height * math.tan(math.radians(slope))
    length = height / math.cos(math.radians(slope))
    side = hopper_panel(name, width, length, inset, wall)
    side = s3d.transform(side, y=(depth - inset - wall) / 2, rx=90 - slope)
    twin = s3d.transform(s3d.copy(side), mirror="y")
    back = hopper_panel(name + " back", depth, length, inset, wall)
    back = s3d.transform(back, x=(width - inset - wall) / 2, rx=90 - slope, rz=-90)
    return s3d.join(side, twin, back)


def hopper_panel(name, span, length, inset, wall):
    outline = s3d.poly(
        [
            (-span / 2, length / 2),
            (span / 2, length / 2),
            (span / 2 - inset, -length / 2),
            (-span / 2 + inset, -length / 2),
        ]
    )
    return s3d.extrude(name, outline, wall, both=True)
