import math

import sand3d as s3d


def actuator_cap_alone():
    b0 = actuator_cap_body()
    return s3d.assembly("actuator_cap_alone", b0)


def actuator_cap_body():
    return s3d.group(
        "actuator_cap_body",
        s3d.transform(actuator_cap("actuator_cap"), x=0, y=0, z=4.63, rx=0, ry=0, rz=0),
    )


def actuator_cap(name, diameter=21.75, height=9.26, radius=10.94, bore_d=9.65, bore_depth=3.06):
    base_z = -height / 2
    sphere_center = height / 2 - radius
    cap = s3d.at(s3d.sphere(name, 2 * radius), z=sphere_center - radius)
    cap = s3d.split(cap, s3d.Frame((0, 0, base_z)), keep="above")
    return cap_bore(cap, bore_d, bore_depth + bore_depth / 4)


def cap_bore(cap, diameter, depth):
    bore = s3d.Frame((0, -5.86, -0.09), normal=(0, -0.64, 0.77))
    return s3d.hole(cap, diameter, depth=depth, on=bore)
