import math

import sand3d as s3d


def top_cover_alone():
    b0 = top_cover_body()
    return s3d.assembly("top_cover_alone", b0)


def top_cover_body():
    return s3d.group(
        "top_cover_body",
        s3d.transform(top_cover("top_cover"), x=0, y=0, z=1.8, rx=0, ry=0, rz=0),
    )


def top_cover(name, w=64.6, l=128, h=3.6, floor=1.6, radius=12, land=2, tab_w=22):
    end_step = h / 2
    cy = end_step / 2
    length = l - h - end_step
    body = s3d.at(s3d.extrude(name, s3d.rect(w, length, r=h), h, both=True), y=cy)
    tool_x = trough("crosswise", w / 2 - land, h, floor, radius, l)
    tool_y = s3d.at(trough("lengthwise", length / 2 - land, h, floor, radius, w), rz=90, y=cy)
    s3d.cut(body, s3d.intersect(tool_x, tool_y))
    tab = s3d.at(s3d.extrude("lower tab", s3d.rect(tab_w, h), floor), y=-l / 2 + h / 2, z=-h / 2)
    upper = s3d.at(
        s3d.extrude("upper tab", s3d.rect(w - tab_w - land, end_step), floor),
        y=l / 2 - end_step / 2,
        z=-h / 2,
    )
    return s3d.join(body, tab, upper)


def trough(name, edge, height, floor, radius, length):
    bottom = -height / 2 + floor
    rise = height - floor
    run = math.sqrt(radius * radius - (radius - rise) ** 2)
    flat = edge - run
    angle = math.degrees(math.acos((radius - rise) / radius))
    center_z = bottom + radius
    profile = s3d.poly(
        [
            (-edge, height * 2),
            (-edge, height / 2),
            s3d.arc(center=(-flat, center_z), r=radius, start=270 - angle, end=270),
            (flat, bottom),
            s3d.arc(center=(flat, center_z), r=radius, start=270, end=270 + angle),
            (edge, height * 2),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
