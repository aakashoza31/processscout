import math

import sand3d as s3d


def stepped_sleeve_alone():
    b0 = stepped_sleeve_body()
    return s3d.assembly("stepped_sleeve_alone", b0)


def stepped_sleeve_body():
    return s3d.group(
        "stepped_sleeve_body",
        s3d.transform(stepped_sleeve("stepped_sleeve"), x=0, y=0, z=3.19, rx=0, ry=0, rz=0),
    )


def stepped_sleeve(
    name,
    large_d=6.39,
    large_len=25.4,
    small_d=3.17,
    small_len=12.7,
    large_bore=3.85,
    small_bore=2.22,
):
    large = s3d.tube(name, large_d, large_bore, large_len)
    s3d.at(large, rx=90, y=6.35)
    small = s3d.tube(name, small_d, small_bore, small_len)
    s3d.at(small, rx=90, y=19.05)
    s3d.join(large, small)
    return large
