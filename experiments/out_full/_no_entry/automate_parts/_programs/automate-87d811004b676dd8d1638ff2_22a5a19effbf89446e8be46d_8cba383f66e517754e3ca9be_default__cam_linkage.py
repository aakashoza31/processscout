import math

import sand3d as s3d


def cam_linkage_alone():
    b0 = cam_linkage_body()
    return s3d.assembly("cam_linkage_alone", b0)


def cam_linkage_body():
    return s3d.group(
        "cam_linkage_body",
        s3d.transform(cam_linkage("cam_linkage"), x=0, y=0, z=81.27, rx=0, ry=0, rz=0),
    )


def cam_linkage(
    name,
    w=38.1,
    d=25.4,
    h=159.4,
    shoulder=31.7,
    waist=-10,
    swell=-44.2,
    corner=6.35,
    top=81.27,
    cx=-1.994,
):
    bottom = top - h
    body = s3d.loft(
        name,
        s3d.station(bottom, 2 * corner, d - 2 * corner, n=3),
        s3d.station(bottom + corner, 3 * corner, d, n=4),
        s3d.station(swell - corner, w - corner, d, n=4),
        s3d.station(swell, w, d, n=4),
        s3d.station(swell + corner, w - corner / 2, d, n=4),
        s3d.station(waist - corner, w - 3 * corner, d, n=4),
        s3d.station(waist, w - 3 * corner, d, n=4),
        s3d.station(0, w - 3 * corner, d, n=4),
        s3d.station(shoulder / 2, w - 2 * corner, d, n=4),
        s3d.station(shoulder, w, d, n=6),
        s3d.station(shoulder + 2 * corner, w, d, n=40),
        s3d.station(top, w, d, n=40),
    )
    trim = s3d.at(s3d.extrude("trim", s3d.rect(w, d), h, both=True), z=top - h / 2)
    body = s3d.intersect(body, trim)
    return s3d.at(body, x=cx)
