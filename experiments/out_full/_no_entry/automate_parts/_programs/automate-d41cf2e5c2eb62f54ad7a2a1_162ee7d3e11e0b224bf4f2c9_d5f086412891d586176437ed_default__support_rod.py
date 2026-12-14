import math

import sand3d as s3d


def support_rod_alone():
    b0 = support_rod_body()
    return s3d.assembly("support_rod_alone", b0)


def support_rod_body():
    return s3d.group(
        "support_rod_body",
        s3d.transform(support_rod("support_rod"), x=0, y=0, z=207.54, rx=0, ry=0, rz=0),
    )


def support_rod(name, small_d=40.64, small_l=92.41, large_d=50.8, large_l=317.59):
    step_h = (large_d - small_d) / 2
    total_h = small_l + step_h + large_l
    low_z = -total_h / 2
    small = s3d.at(s3d.cylinder("small_shaft", small_d, small_l), z=low_z)
    transition = s3d.at(s3d.cone("transition", large_d, step_h, d2=small_d), z=low_z + small_l)
    large = s3d.at(s3d.cylinder("large_shaft", large_d, large_l), z=low_z + small_l + step_h)
    s3d.join(large, small, transition)
    return large
