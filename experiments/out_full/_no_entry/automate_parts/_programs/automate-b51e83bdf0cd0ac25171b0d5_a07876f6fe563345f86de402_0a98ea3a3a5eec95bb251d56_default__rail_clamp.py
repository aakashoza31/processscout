import math

import sand3d as s3d


def rail_clamp_alone():
    b0 = rail_clamp_body()
    return s3d.assembly("rail_clamp_alone", b0)


def rail_clamp_body():
    return s3d.group(
        "rail_clamp_body",
        s3d.transform(rail_clamp("rail_clamp"), x=0, y=0, z=22.91, rx=0, ry=0, rz=0),
    )


def rail_clamp(
    name,
    w=30,
    d=45,
    h=45,
    axis_y=0.93,
    foot_h=10,
    lip=2,
    waist_d=25.7,
    waist_z=4.37,
    bore_d=15.6,
    pilot_d=6.95,
    top_z=22.37,
    edge_r=1,
):
    low = top_z - h
    shoulder = low + foot_h
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h), y=axis_y, z=low)
    clip = s3d.extrude("clip", s3d.rect(w, d * 2), h * 2, both=True)
    body = s3d.intersect(body, clip)
    body = waist_groove(body, d, waist_d, shoulder + lip, waist_z, top_z - lip, axis_y, h)
    body = dovetail_cut(body, w, d, low, shoulder)
    s3d.fillet(body, edge_r, edges="top")
    s3d.hole(body, pilot_d, on=(0, axis_y))
    s3d.hole(
        body,
        bore_d,
        depth=top_z + waist_z - lip,
        on=s3d.Frame((0, axis_y, top_z)),
        csk=(bore_d + edge_r, 90),
    )
    return body


def waist_groove(ob, d, inner_d, bottom, middle, top, y, height):
    groove = s3d.revolve(
        "groove", [(inner_d / 2, middle), (d / 2, bottom), (d, bottom), (d, top), (d / 2, top)]
    )
    groove = s3d.at(groove, y=y)
    half = s3d.at(s3d.extrude("half", s3d.rect(d * 2, d), height * 2, both=True), y=y + d / 2)
    return s3d.cut(ob, s3d.intersect(groove, half))


def dovetail_cut(ob, w, d, low, shoulder):
    outline = s3d.poly([(w * 0.4, low), (w, low), (w, shoulder), (w / 3, shoulder)])
    tool = s3d.at(s3d.extrude("dovetail", outline, d * 2, both=True), rx=90)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, twin)
