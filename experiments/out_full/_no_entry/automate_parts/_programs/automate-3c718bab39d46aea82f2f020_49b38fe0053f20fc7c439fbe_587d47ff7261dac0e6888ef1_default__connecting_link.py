import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=400, width=50, height=100, bore_d=80, boss_d=100):
    end_offset = length / 2 - boss_d / 2
    body_length = length - boss_d
    body = s3d.extrude(name + "_body", s3d.rect(body_length, width), height, both=True)
    left = s3d.at(s3d.cylinder(name + "_boss", boss_d, width), x=-end_offset, rx=90, y=width / 2)
    right = s3d.at(s3d.cylinder(name + "_boss", boss_d, width), x=end_offset, rx=90, y=width / 2)
    link = s3d.join(body, left, right)
    s3d.hole(
        link,
        bore_d,
        on=[s3d.local(link, x=-end_offset, rx=90), s3d.local(link, x=end_offset, rx=90)],
    )
    return link
