import math

import sand3d as s3d


def tee_connector_alone():
    b0 = tee_connector_body()
    return s3d.assembly("tee_connector_alone", b0)


def tee_connector_body():
    return s3d.group(
        "tee_connector_body",
        s3d.transform(tee_connector("tee_connector"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def tee_connector(name, height=50.8, outer=28.57, inner=25.4, branch_length=25.4, width=39.69):
    axis_x = width / 2 - branch_length
    body = s3d.at(s3d.extrude(name, s3d.circle(outer), height, both=True), x=axis_x)
    branch = s3d.at(s3d.extrude("branch", s3d.circle(outer), branch_length), x=axis_x, ry=90)
    body = s3d.join(body, branch)
    body = passages(body, inner, height, branch_length, axis_x, width / 2)
    return body


def passages(ob, diameter, height, length, axis_x, end_x):
    s3d.hole(ob, diameter, on=s3d.Frame((axis_x, 0, height / 2)), depth=height)
    s3d.hole(ob, diameter, on=s3d.Frame((end_x, 0, 0), normal=(1, 0, 0)), depth=length)
    return ob
