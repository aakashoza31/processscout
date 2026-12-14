import math

import sand3d as s3d


def enclosure_shell_alone():
    b0 = enclosure_shell_body()
    return s3d.assembly("enclosure_shell_alone", b0)


def enclosure_shell_body():
    return s3d.group(
        "enclosure_shell_body",
        s3d.transform(enclosure_shell("enclosure_shell"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def enclosure_shell(
    name,
    w=72,
    length=131.6,
    h=40,
    wall=3.6,
    end_offset=0.8,
    port_y=43.8,
    port_d=22,
    recess_d=29,
    end_port_d=25,
):
    radius = 2 * wall
    outer = s3d.extrude(name, s3d.rect(w, length - 2 * end_offset, r=radius), h, both=True)
    s3d.chamfer(outer, wall / 2, edges="top bottom")
    outer = s3d.at(outer, y=end_offset)
    cavity = s3d.extrude(
        "cavity", s3d.rect(w - 2 * wall, length - 2 * end_offset - 2 * wall, r=wall), h
    )
    cavity = s3d.at(cavity, y=end_offset, z=-h / 2 + wall)
    opening = s3d.extrude(
        "opening",
        s3d.rect(w - 4 * wall, length - 2 * end_offset - 4 * wall, r=radius),
        h,
        both=True,
    )
    opening = s3d.at(opening, y=end_offset)
    body = s3d.cut(outer, cavity, opening)
    side_port(body, w, wall, port_y, port_d, recess_d)
    s3d.hole(
        body, end_port_d, depth=wall / 2, on=s3d.Frame((-20.01, length / 2, 0), normal=(0, 1, 0))
    )
    return body


def side_port(body, w, wall, y, d, recess):
    s3d.hole(body, d, on=s3d.Frame((w / 2, y, 0), normal=(1, 0, 0)), depth=wall * 2)
    s3d.hole(body, recess, on=s3d.Frame((w / 2 - wall, y, 0), normal=(-1, 0, 0)), depth=wall / 2)
    return body
