import math

import sand3d as s3d


def fan_blade_alone():
    b0 = fan_blade_body()
    return s3d.assembly("fan_blade_alone", b0)


def fan_blade_body():
    return s3d.group(
        "fan_blade_body",
        s3d.transform(fan_blade("fan_blade"), x=0, y=0, z=7.81, rx=0, ry=0, rz=0),
    )


def fan_blade(
    name, span=160, width=21.86, thickness=3, hub_d=5, bore_d=2.1, hub_h=10, hub_z=1.88, pitch=40
):
    blade = blade_half(name, span / 2, width, thickness, pitch)
    twin = s3d.transform(s3d.copy(blade), rz=180)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_h), z=hub_z - hub_h / 2)
    s3d.join(hub, blade, twin)
    s3d.hole(hub, bore_d)
    return hub


def blade_half(name, length, width, thickness, pitch):
    blade = s3d.loft(
        name,
        s3d.station(0, thickness, width * 0.15),
        s3d.station(length * 0.25, thickness, width * 0.6, x=-thickness / 2, y=-width * 0.12),
        s3d.station(length * 0.5, thickness, width * 0.8, x=-thickness / 2, y=-width * 0.15),
        s3d.station(length * 0.75, thickness, width * 0.65, x=-thickness / 2, y=-width * 0.12),
        s3d.station(length, thickness / 2, width * 0.4, x=-thickness / 2),
    )
    blade = s3d.transform(blade, rz=pitch)
    return s3d.transform(blade, ry=90)
