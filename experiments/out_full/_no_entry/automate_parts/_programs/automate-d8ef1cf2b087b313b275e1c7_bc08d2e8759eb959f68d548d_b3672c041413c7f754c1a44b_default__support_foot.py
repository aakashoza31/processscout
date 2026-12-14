import math

import sand3d as s3d


def support_foot_alone():
    b0 = support_foot_body()
    return s3d.assembly("support_foot_alone", b0)


def support_foot_body():
    return s3d.group(
        "support_foot_body",
        s3d.transform(support_foot("support_foot"), x=0, y=0, z=7.25, rx=0, ry=0, rz=0),
    )


def support_foot(name, height=14.5, bottom_d=18.09, top_d=25):
    body = s3d.cone(name, bottom_d, height, d2=top_d)
    body = s3d.at(body, z=-height / 2)
    s3d.fillet(body, 0.25, edges="bottom")
    return body
