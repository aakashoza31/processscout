import math

import sand3d as s3d


def link_bar_alone():
    b0 = link_bar_body()
    return s3d.assembly("link_bar_alone", b0)


def link_bar_body():
    return s3d.group(
        "link_bar_body",
        s3d.transform(link_bar("link_bar"), x=0, y=0, z=3.9, rx=0, ry=0, rz=0),
    )


def link_bar(name, w=30.3, d=11.4, t=7.8, bore=6.2, pitch=8.05, end_bore=5.2):
    body = s3d.extrude(name, s3d.rect(w, d, r=d / 2), t, both=True)
    s3d.hole(body, bore)
    s3d.hole(body, end_bore, on=s3d.grid(2, 1, 2 * pitch))
    s3d.hole(body, end_bore + 1, depth=0.8, on=s3d.grid(2, 1, 2 * pitch))
    return body
