import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=687.32, rx=0, ry=0, rz=0),
    )


def connecting_link(name, length=4533.94, depth=635, height=1268):
    a = -1579.65
    b = 1785.85
    da = 1270
    db = 889
    web_profile = s3d.poly([(a, -da / 2), (b, -db / 2), (b, db / 2), (a, da / 2)])
    web = s3d.extrude(name, web_profile, depth, both=True)
    web = s3d.at(web, rx=90)
    left = s3d.at(s3d.cylinder("left_end", da, depth), x=a, y=depth / 2, rx=90)
    right = s3d.at(s3d.cylinder("right_end", db, depth), x=b, y=depth / 2, rx=90)
    link = s3d.join(web, left, right)
    s3d.hole(link, 462.32, on=s3d.Frame((a, 0, 0), normal=(0, 1, 0)))
    s3d.hole(link, 497.69, on=s3d.Frame((b, 0, 0), normal=(0, 1, 0)))
    return link
