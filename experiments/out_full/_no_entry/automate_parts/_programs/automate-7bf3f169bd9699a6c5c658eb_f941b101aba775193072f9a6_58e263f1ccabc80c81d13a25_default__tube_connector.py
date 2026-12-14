import math

import sand3d as s3d


def tube_connector_alone():
    b0 = tube_connector_body()
    return s3d.assembly("tube_connector_alone", b0)


def tube_connector_body():
    return s3d.group(
        "tube_connector_body",
        s3d.transform(tube_connector("tube_connector"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def tube_connector(name, width=65, length=100, height=65, outer_d=30, bore_d=28):
    junction_x = -(width - outer_d) / 2
    junction_z = -(height - outer_d) / 2
    reach_x = width - outer_d / 2
    reach_z = height - outer_d / 2
    body = s3d.at(
        s3d.extrude(name, s3d.circle(outer_d), length, both=True), x=junction_x, z=junction_z, rx=90
    )
    branch_x = s3d.at(
        s3d.extrude("x_branch", s3d.circle(outer_d), reach_x), x=junction_x, z=junction_z, ry=90
    )
    branch_z = s3d.at(
        s3d.extrude("z_branch", s3d.circle(outer_d), reach_z), x=junction_x, z=junction_z
    )
    body = s3d.join(body, branch_x, branch_z)
    return connector_bores(body, bore_d, junction_x, junction_z, length, reach_x, reach_z)


def connector_bores(body, diameter, x, z, length, reach_x, reach_z):
    body = s3d.hole(body, diameter, on=s3d.Frame((x, -length / 2, z), normal=(0, -1, 0)))
    body = s3d.hole(
        body, diameter, on=s3d.Frame((x + reach_x, 0, z), normal=(1, 0, 0)), depth=reach_x
    )
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, z + reach_z)), depth=reach_z)
