import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=150, width=20, height=20, bore_d=12, pitch=110):
    link = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.hole(link, bore_d, on=s3d.grid(2, 1, pitch, 0).turn(rx=90))
    return link
