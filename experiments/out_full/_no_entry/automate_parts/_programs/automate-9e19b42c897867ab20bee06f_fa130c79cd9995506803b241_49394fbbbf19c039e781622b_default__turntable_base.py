import math

import sand3d as s3d


def turntable_base_alone():
    b0 = turntable_base_body()
    return s3d.assembly("turntable_base_alone", b0)


def turntable_base_body():
    return s3d.group(
        "turntable_base_body",
        s3d.transform(turntable_base("turntable_base"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def turntable_base(name, diameter=200, base_height=50, hub_diameter=80, hub_height=30):
    base = s3d.at(s3d.cylinder(name, diameter, base_height), z=-base_height + 10)
    hub = s3d.at(s3d.cylinder("hub", hub_diameter, hub_height), z=base_height - hub_height - 10)
    s3d.join(base, hub)
    return base
