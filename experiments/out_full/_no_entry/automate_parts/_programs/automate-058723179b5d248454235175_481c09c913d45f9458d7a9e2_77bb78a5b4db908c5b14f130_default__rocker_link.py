import math

import sand3d as s3d


def rocker_link_alone():
    b0 = rocker_link_body()
    return s3d.assembly("rocker_link_alone", b0)


def rocker_link_body():
    return s3d.group(
        "rocker_link_body",
        s3d.transform(rocker_link("rocker_link"), x=0, y=0, z=130, rx=0, ry=0, rz=0),
    )


def rocker_link(name, width=60, thickness=8, length=260, bore=16, pitch=200):
    web_length = length - width
    web = s3d.at(s3d.extrude("web", s3d.rect(width, web_length), thickness, both=True), rx=90)
    cap = s3d.at(s3d.cylinder("end", width, thickness), rx=90, y=thickness / 2, z=web_length / 2)
    other = s3d.transform(s3d.copy(cap), mirror="z")
    link = s3d.join(web, cap, other)
    frames = s3d.grid(1, 2, 0, pitch).turn(rx=90)
    s3d.hole(link, bore, on=frames)
    return link
