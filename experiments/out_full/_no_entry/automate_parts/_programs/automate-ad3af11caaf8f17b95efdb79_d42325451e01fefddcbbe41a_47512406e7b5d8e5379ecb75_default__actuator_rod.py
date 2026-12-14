import math

import sand3d as s3d


def actuator_rod_alone():
    b0 = actuator_rod_body()
    return s3d.assembly("actuator_rod_alone", b0)


def actuator_rod_body():
    return s3d.group(
        "actuator_rod_body",
        s3d.transform(actuator_rod("actuator_rod"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def actuator_rod(name, length=179.65, large_d=9.53, small_d=7.94):
    large_len = 157.66
    small_len = 21.59
    taper_len = length - large_len - small_len
    main = s3d.at(s3d.extrude("main", s3d.circle(large_d), large_len, both=True), ry=90, x=-10.6)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(small_d), small_len, both=True), ry=90, x=79.03)
    taper = s3d.at(s3d.cone("taper", large_d, taper_len, d2=small_d), ry=-90, x=-89.63)
    return s3d.join(main, tip, taper)
