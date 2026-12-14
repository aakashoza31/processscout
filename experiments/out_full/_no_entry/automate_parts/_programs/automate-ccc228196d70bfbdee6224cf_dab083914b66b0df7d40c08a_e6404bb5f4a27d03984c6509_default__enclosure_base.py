import math

import sand3d as s3d


def enclosure_base_alone():
    b0 = enclosure_base_body()
    return s3d.assembly("enclosure_base_alone", b0)


def enclosure_base_body():
    return s3d.group(
        "enclosure_base_body",
        s3d.transform(enclosure_base("enclosure_base"), x=0, y=0, z=19.5, rx=0, ry=0, rz=0),
    )


def enclosure_base(
    name, w=169, d=99, h=39, corner_r=5, end_wall=9, side_wall=4.5, web=18, passage=25, floor=3
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner_r), h, both=True)
    cavity_width = (w - 2 * end_wall - web) / 2
    cavity_pitch = cavity_width + web
    hollow_bays(body, cavity_width, d - 2 * side_wall, corner_r, h - floor, cavity_pitch, h / 2)
    open_passage(body, web, passage, h - floor, h / 2)
    return body


def hollow_bays(body, width, depth, radius, height, pitch, top):
    tool = s3d.extrude("bay", s3d.rect(width, depth, r=radius), height)
    tool = s3d.at(tool, on=s3d.grid(2, 1, pitch), z=top - height)
    s3d.cut(body, tool)


def open_passage(body, width, depth, height, top):
    tool = s3d.at(s3d.extrude("passage", s3d.rect(width + 2, depth), height), z=top - height)
    s3d.cut(body, tool)
