import math

import sand3d as s3d


def servo_crank_alone():
    b0 = servo_crank_body()
    return s3d.assembly("servo_crank_alone", b0)


def servo_crank_body():
    return s3d.group(
        "servo_crank_body",
        s3d.transform(servo_crank("servo_crank"), x=0, y=0, z=16.45, rx=0, ry=0, rz=0),
    )


def servo_crank(name, width=12.98, thick=6, height=32.91):
    upper_x = 2.06
    upper_z = 13.46
    lower_x = 0.01
    lower_z = -9.96
    upper_r = 3
    lower_r = 6.5
    upper = s3d.extrude("upper", s3d.circle(upper_r * 2), thick, both=True)
    upper = s3d.at(upper, rx=90)
    upper = s3d.at(upper, x=upper_x, z=upper_z)
    lower = s3d.extrude("lower", s3d.circle(lower_r * 2), thick, both=True)
    lower = s3d.at(lower, rx=90)
    lower = s3d.at(lower, x=lower_x, z=lower_z)
    web = s3d.extrude(
        "web", s3d.poly([(-0.8, 13.5), (4.9, 13.5), (6.4, -9), (-6.3, -9)]), thick, both=True
    )
    web = s3d.at(web, rx=90)
    part = s3d.join(lower, upper, web)
    s3d.hole(part, upper_r, on=[s3d.Frame((upper_x, 0, upper_z), normal=(0, 1, 0))])
    s3d.hole(part, upper_r, on=[s3d.Frame((lower_x, 0, lower_z), normal=(0, 1, 0))])
    return part
