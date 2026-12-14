import math

import sand3d as s3d


def router_spindle_alone():
    b0 = router_spindle_body()
    return s3d.assembly("router_spindle_alone", b0)


def router_spindle_body():
    return s3d.group(
        "router_spindle_body",
        s3d.transform(router_spindle("router_spindle"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def router_spindle(name, w=114, d=100, h=90, shaft_d=25, shaft_l=25.95, tip_d=3, cone_l=19.05):
    body_h = h / 2
    body = s3d.box(name, w, d, body_h)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), z=-shaft_l)
    tip = s3d.at(s3d.cone("tip", tip_d, cone_l, d2=shaft_d), z=-shaft_l - cone_l)
    s3d.join(body, shaft, tip)
    return body
