import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def connecting_link(name, thickness=7.5, width=20, length=70, bore_d=6):
    radius = width / 2
    half_centres = (length - width) / 2
    link = s3d.extrude(name, s3d.rect(length, width, r=radius), thickness, both=True)
    link = s3d.at(link, ry=90)
    face = link.face("+X")
    s3d.hole(link, bore_d, on=face.move(y=-half_centres - 2))
    s3d.hole(link, bore_d, on=face.move(y=half_centres + 2))
    return link
