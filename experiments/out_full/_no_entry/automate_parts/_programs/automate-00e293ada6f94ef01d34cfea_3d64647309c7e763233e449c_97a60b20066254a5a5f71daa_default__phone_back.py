import math

import sand3d as s3d


def phone_back_alone():
    b0 = phone_back_body()
    return s3d.assembly("phone_back_alone", b0)


def phone_back_body():
    return s3d.group(
        "phone_back_body",
        s3d.transform(phone_back("phone_back"), x=0, y=0, z=3.75, rx=0, ry=0, rz=0),
    )


def phone_back(name, w=139.65, d=68.65, t=7.5):
    corner = t * 1.25
    edge = t * 0.447
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), t, both=True)
    s3d.fillet(body, edge, edges="top bottom")
    panel_w = w - 8
    panel_d = d - 8
    panel = s3d.rect(panel_w, panel_d)
    s3d.pocket(body, panel, depth=0.12, on=s3d.bbox(body, "+Z"))
    s3d.pocket(body, s3d.circle(10), depth=0.18, on=s3d.bbox(body, "+Z").move(y=-d / 2 + 11))
    return body
