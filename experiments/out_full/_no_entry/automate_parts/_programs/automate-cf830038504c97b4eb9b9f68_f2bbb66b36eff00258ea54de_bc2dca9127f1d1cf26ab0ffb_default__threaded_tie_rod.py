import math

import sand3d as s3d


def threaded_tie_rod_alone():
    b0 = threaded_tie_rod_body()
    return s3d.assembly("threaded_tie_rod_alone", b0)


def threaded_tie_rod_body():
    return s3d.group(
        "threaded_tie_rod_body",
        s3d.transform(threaded_tie_rod("threaded_tie_rod"), x=0, y=0, z=10.16, rx=0, ry=0, rz=0),
    )


def threaded_tie_rod(name, length=75.69, major_d=19.05, minor_d=15.75, pitch=2.4):
    rod = s3d.thread(name, major_d, length, pitch)
    return s3d.at(rod, x=0.03 - length / 2, y=0, z=0, ry=90)
