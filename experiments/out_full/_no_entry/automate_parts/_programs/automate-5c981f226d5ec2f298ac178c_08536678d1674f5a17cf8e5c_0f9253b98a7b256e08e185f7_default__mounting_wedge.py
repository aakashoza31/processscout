import math

import sand3d as s3d


def mounting_wedge_alone():
    b0 = mounting_wedge_body()
    return s3d.assembly("mounting_wedge_alone", b0)


def mounting_wedge_body():
    return s3d.group(
        "mounting_wedge_body",
        s3d.transform(mounting_wedge("mounting_wedge"), x=0, y=0, z=16, rx=0, ry=0, rz=0),
    )


def mounting_wedge(name, w=32, d=24, h=32, t=2, bore_d=8, bore_x=5.18):
    x = w / 2
    z = h / 2
    profile = s3d.poly([(-x, z), (x, z), (x, -z), (x - t, -z), (x - t, z - t), (-x, z - t)])
    body = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    body = add_webs(body, w, d, h, t)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z").move(x=bore_x))
    return body


def add_webs(body, w, d, h, t):
    outline = s3d.poly([(-w / 2, h / 2 - t), (w / 2 - t, h / 2 - t), (w / 2 - t, -h / 2)])
    web = s3d.at(s3d.extrude("web", outline, t, both=True), rx=90, y=(d - t) / 2)
    twin = s3d.transform(s3d.copy(web), mirror="y")
    return s3d.join(body, web, twin)
