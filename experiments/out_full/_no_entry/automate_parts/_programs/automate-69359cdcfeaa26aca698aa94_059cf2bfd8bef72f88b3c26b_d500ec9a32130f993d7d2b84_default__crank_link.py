import math

import sand3d as s3d


def crank_link_alone():
    b0 = crank_link_body()
    return s3d.assembly("crank_link_alone", b0)


def crank_link_body():
    return s3d.group(
        "crank_link_body",
        s3d.transform(crank_link("crank_link"), x=0, y=0, z=26.5, rx=0, ry=0, rz=0),
    )


def crank_link(name, length=130, width=30, height=53):
    web_thickness = 10
    hub_diameter = width
    pin_diameter = 14
    web = s3d.extrude(name, s3d.slot(length - width, width), web_thickness, both=True)
    web = s3d.at(web, z=-height / 2 + web_thickness / 2)
    left_hub = s3d.at(s3d.cylinder("left_hub", hub_diameter, web_thickness), x=-50, z=-height / 2)
    right_hub = s3d.at(s3d.cylinder("right_hub", hub_diameter, 30), x=50, z=-26.5)
    pin = s3d.at(s3d.cylinder("pin", pin_diameter, 23), x=50, z=3.5)
    part = s3d.join(web, left_hub, right_hub, pin)
    s3d.hole(part, 4.5, on=(50, 0), depth=height)
    s3d.hole(part, pin_diameter, on=(-50, 0), depth=web_thickness)
    return part
