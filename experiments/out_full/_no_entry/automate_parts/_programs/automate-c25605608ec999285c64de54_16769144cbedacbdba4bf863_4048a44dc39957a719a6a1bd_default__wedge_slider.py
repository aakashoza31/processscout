import math

import sand3d as s3d


def wedge_slider_alone():
    b0 = wedge_slider_body()
    return s3d.assembly("wedge_slider_alone", b0)


def wedge_slider_body():
    return s3d.group(
        "wedge_slider_body",
        s3d.transform(wedge_slider("wedge_slider"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def wedge_slider(name, width=29.33, depth=25.4, length=76.2):
    profile = s3d.poly([(-width / 2, -depth / 2), (width / 2, -depth / 2), (0, depth / 2)])
    body = s3d.extrude(name, profile, length)
    return s3d.at(body, z=-length / 2)
