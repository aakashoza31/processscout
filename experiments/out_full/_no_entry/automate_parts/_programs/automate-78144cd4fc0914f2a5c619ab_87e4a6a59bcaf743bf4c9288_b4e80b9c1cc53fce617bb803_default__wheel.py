import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=6.67, rx=0, ry=0, rz=0),
    )


def wheel(name, diameter=38.77, bore_d=10.08, hub_d=13.21, disk_h=8.89, hub_h=4.45):
    disk = s3d.extrude(name, s3d.circle(diameter), disk_h, both=True)
    disk = s3d.at(disk, z=-hub_h / 2)
    hub = s3d.extrude("hub", s3d.circle(hub_d), hub_h, both=True)
    hub = s3d.at(hub, z=disk_h / 2)
    s3d.join(disk, hub)
    s3d.hole(disk, bore_d, depth=hub_h, on=disk.face("top"))
    return disk
