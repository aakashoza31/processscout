import math

import sand3d as s3d


def triangular_link_alone():
    b0 = triangular_link_body()
    return s3d.assembly("triangular_link_alone", b0)


def triangular_link_body():
    return s3d.group(
        "triangular_link_body",
        s3d.transform(triangular_link("triangular_link"), x=0, y=0, z=50.75, rx=0, ry=0, rz=0),
    )


def triangular_link(
    name,
    w=172.49,
    t=4.32,
    h=101.5,
    bore_d=21.59,
    bore_x=-59.58,
    bore_z=14.31,
    pitch_x=49.5,
    pitch_z=57.15,
):
    profile = s3d.poly([(-w / 2, -h / 2), (-w / 2, h / 2), (w / 2, -h / 2)])
    plate = s3d.extrude(name, profile, t, both=True)
    plate = link_bores(plate, bore_d, bore_x, bore_z, pitch_x, pitch_z)
    return s3d.transform(plate, rx=90)


def link_bores(plate, diameter, x, z, dx, dz):
    s3d.hole(plate, diameter, on=(x, z))
    s3d.hole(plate, diameter, on=(x, z - dz))
    return s3d.hole(plate, diameter, on=(x + dx, z - dz / 2))
