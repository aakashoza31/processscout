import math

import sand3d as s3d


def two_hole_link_alone():
    b0 = two_hole_link_body()
    return s3d.assembly("two_hole_link_alone", b0)


def two_hole_link_body():
    return s3d.group(
        "two_hole_link_body",
        s3d.transform(two_hole_link("two_hole_link"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def two_hole_link(name, thickness=15, length=100, height=30, bore_d=25):
    spacing = length - height
    web = s3d.extrude(name, s3d.rect(thickness, spacing), height, both=True)
    end = s3d.extrude("end", s3d.circle(height), thickness, both=True)
    end = s3d.at(end, ry=90, y=-spacing / 2)
    far_end = s3d.transform(s3d.copy(end), mirror="y")
    s3d.join(web, end, far_end)
    bore = s3d.extrude("bore", s3d.circle(bore_d), thickness + 2, both=True)
    bore = s3d.at(bore, ry=90)
    tools = s3d.at(bore, on=s3d.grid(1, 2, 0, spacing))
    s3d.cut(web, tools)
    return web
