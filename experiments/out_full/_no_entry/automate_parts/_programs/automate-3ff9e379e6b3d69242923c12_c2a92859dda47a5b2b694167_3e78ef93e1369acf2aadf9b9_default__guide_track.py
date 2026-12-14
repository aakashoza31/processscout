import math

import sand3d as s3d


def guide_track_alone():
    b0 = guide_track_body()
    return s3d.assembly("guide_track_alone", b0)


def guide_track_body():
    return s3d.group(
        "guide_track_body",
        s3d.transform(guide_track("guide_track"), x=0, y=0, z=8.73, rx=0, ry=0, rz=0),
    )


def guide_track(name, width=34.93, length=2438.4, height=17.46):
    wall = 3.0
    inside_width = width - 2 * wall
    base_h = height - 2 * wall
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (width / 2, height / 2),
            (inside_width / 2, height / 2),
            (inside_width / 2, -height / 2 + wall),
            (-inside_width / 2, -height / 2 + wall),
            (-inside_width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    return s3d.extrude(name, profile, length, both=True, on=s3d.Frame(normal=(0, 1, 0)))
