import math

import sand3d as s3d


def mounting_hub_alone():
    b0 = mounting_hub_body()
    return s3d.assembly("mounting_hub_alone", b0)


def mounting_hub_body():
    return s3d.group(
        "mounting_hub_body",
        s3d.transform(mounting_hub("mounting_hub"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def mounting_hub(name, d=78.74, h=25.4, bore_d=76.2, land=2.54, bolt_d=6.35, drill_angle=118):
    hub = s3d.extrude(name, s3d.circle(d), h, both=True)
    hub = recess(hub, bore_d, h, land, drill_angle)
    radial_bore(hub, bolt_d, d, -20.26, 9.83, 5.77)
    radial_bore(hub, bolt_d, d, 21.54, -7.38, 5.77)
    radial_bore(hub, bolt_d, d, -26.23, -12.72, -1.81)
    radial_bore(hub, bolt_d, d, 27.35, 9.33, -1.81)
    return hub


def recess(ob, diameter, height, land, angle):
    depth = diameter / 2 / math.tan(math.radians(angle / 2))
    tool = s3d.revolve(
        "drill recess",
        [
            (0, -height / 2),
            (diameter / 2, -height / 2),
            (diameter / 2, -height / 2 + land),
            (0, -height / 2 + land + depth),
        ],
    )
    return s3d.cut(ob, tool)


def radial_bore(ob, diameter, span, x, y, z):
    radius = math.hypot(x, y)
    frame = s3d.Frame(
        (x / radius * span / 2, y / radius * span / 2, z), normal=(x / radius, y / radius, 0)
    )
    return s3d.hole(ob, diameter, on=frame, depth=span / 2)
