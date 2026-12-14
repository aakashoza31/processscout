import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def mounting_rail(name, length=1270, width=120.65, height=76.2):
    web_length = length - 50.8
    end_t = (length - web_length) / 2
    wall = width - 95.25
    web = s3d.extrude("web", s3d.rect(web_length, wall), height, both=True)
    web = s3d.at(web, y=-(width / 2 - wall / 2))
    end = s3d.extrude("end", s3d.rect(end_t, width), height, both=True)
    left = s3d.at(s3d.copy(end), x=-(length / 2 - end_t / 2))
    right = s3d.at(end, x=length / 2 - end_t / 2)
    s3d.join(web, left, right)
    return web
