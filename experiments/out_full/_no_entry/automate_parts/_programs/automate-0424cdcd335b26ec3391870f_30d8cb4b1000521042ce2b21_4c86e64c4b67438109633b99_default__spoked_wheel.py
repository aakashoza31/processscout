import math

import sand3d as s3d


def spoked_wheel_alone():
    b0 = spoked_wheel_body()
    return s3d.assembly("spoked_wheel_alone", b0)


def spoked_wheel_body():
    return s3d.group(
        "spoked_wheel_body",
        s3d.transform(spoked_wheel("spoked_wheel"), x=0, y=0, z=17.05, rx=0, ry=0, rz=0),
    )


def spoked_wheel(
    name,
    diameter=34.1,
    width=8,
    bore=6,
    rim_thickness=2,
    hub_diameter=10,
    hole_diameter=8,
    hole_count=5,
):
    web = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim_thickness), z=-width / 2)
    web = web_holes(web, hole_diameter, hole_count, hub_diameter)
    rim = s3d.at(
        s3d.extrude("rim", s3d.circle(diameter), width - rim_thickness),
        z=-width / 2 + rim_thickness,
    )
    rim = s3d.hole(rim, diameter - 2 * rim_thickness, on=rim.face("top"))
    hub = s3d.at(
        s3d.extrude("hub", s3d.circle(hub_diameter), width - rim_thickness),
        z=-width / 2 + rim_thickness,
    )
    hub = hub_chamfer(hub, (hub_diameter - hole_diameter) / 2)
    wheel = s3d.join(web, rim, hub)
    wheel = s3d.hole(wheel, bore, on=s3d.bbox(wheel, "+Z"))
    return s3d.transform(wheel, ry=90)


def web_holes(web, diameter, count, radius):
    return s3d.hole(web, diameter, on=s3d.ring(count, radius, start=180, on=web.face("top")))


def hub_chamfer(hub, size):
    return s3d.chamfer(hub, size, edges="top", angle=45)
