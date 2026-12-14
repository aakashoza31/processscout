import math

import sand3d as s3d


def rear_wheel_alone():
    b0 = rear_wheel_body()
    return s3d.assembly("rear_wheel_alone", b0)


def rear_wheel_body():
    return s3d.group(
        "rear_wheel_body",
        s3d.transform(rear_wheel("rear_wheel"), x=0, y=0, z=10.79, rx=0, ry=0, rz=0),
    )


def rear_wheel(
    name,
    diameter=38.1,
    hub_d=21.59,
    height=21.59,
    wall=1.27,
    rim_height=15.875,
    hub_height=13.97,
    stem_d=5.08,
    stem_length=7.62,
    bolt_d=3.81,
    bolt_radius=6.35,
):
    bottom = -height / 2
    floor = bottom + wall
    web_top = bottom + hub_height
    web_bottom = web_top - wall
    rim_top = bottom + rim_height
    top = height / 2
    outer = diameter / 2
    hub = hub_d / 2
    stem = stem_d / 2
    profile = s3d.poly(
        [
            (wall, web_bottom),
            (hub - wall, web_bottom),
            (hub - wall, floor),
            s3d.arc(center=(hub, floor), r=wall, start=180, end=270),
            (outer - wall, bottom),
            s3d.arc(center=(outer - wall, floor), r=wall, start=270, end=360),
            (outer, rim_top),
            (outer - wall, rim_top),
            (outer - wall, floor),
            (hub, floor),
            (hub, web_top),
            (stem, web_top),
            (stem, top),
            (stem - wall, top),
            (wall, web_bottom),
        ]
    )
    wheel = s3d.revolve(name, profile)
    return web_holes(wheel, bolt_d, bolt_radius, web_top, wall)


def web_holes(wheel, diameter, radius, z, thickness):
    return s3d.hole(wheel, diameter, depth=thickness, on=s3d.ring(6, radius).move(z=z))
