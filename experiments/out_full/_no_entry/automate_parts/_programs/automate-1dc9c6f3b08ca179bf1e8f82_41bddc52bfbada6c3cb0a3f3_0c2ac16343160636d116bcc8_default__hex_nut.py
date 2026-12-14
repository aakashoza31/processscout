import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=14.98, rx=0, ry=0, rz=0),
    )


def hex_nut(name, across_flats=69.28, height=25, bore_d=36.5, pitch=3.5, mouth_d=40.5):
    corner_d = across_flats * 2 / 3**0.5
    outer_r = corner_d / 2
    end_r = across_flats / 2
    bevel_h = (outer_r - end_r) / 3**0.5
    blank = s3d.at(s3d.extrude(name, s3d.polygon(6, corner_d), height, both=True), rz=30)
    profile = [
        (0, -height / 2),
        (end_r, -height / 2),
        (outer_r, -height / 2 + bevel_h),
        (outer_r, height / 2 - bevel_h),
        (end_r, height / 2),
        (0, height / 2),
    ]
    body = s3d.intersect(blank, s3d.revolve("chamfer_limit", profile))
    body = threaded_bore(body, bore_d, mouth_d, height, pitch)
    return body


def threaded_bore(body, bore_d, mouth_d, height, pitch):
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z"), csk=(mouth_d, 90))
    tool = s3d.at(s3d.thread("thread", mouth_d, height + 2 * pitch, pitch), z=-height / 2 - pitch)
    return s3d.cut(body, tool)
