import math

import sand3d as s3d


def coupling_sleeve_alone():
    b0 = coupling_sleeve_body()
    return s3d.assembly("coupling_sleeve_alone", b0)


def coupling_sleeve_body():
    return s3d.group(
        "coupling_sleeve_body",
        s3d.transform(coupling_sleeve("coupling_sleeve"), x=0, y=0, z=47.18, rx=0, ry=0, rz=0),
    )


def coupling_sleeve(name, length=151.61, small_bore=45.88, large_bore=62.71, body_d=87.18):
    half = length / 2
    r_bore = small_bore / 2
    r_large_bore = large_bore / 2
    r_small = large_bore / 2
    r_body = body_d / 2
    x_bore_start = -22.49 - 102.81 / 2
    x_large_start = 53.94 - 39.91 / 2
    x_large_end = 53.94 + 39.91 / 2
    x_step = -11.76
    section = [
        (r_small, -half),
        (r_small, x_step),
        (r_body, x_step),
        (r_body, half),
        (r_large_bore, half),
        (r_large_bore, x_large_start),
        (r_bore, x_large_start),
        (r_bore, x_bore_start),
        (r_bore, -half),
    ]
    sleeve = s3d.revolve(name, section)
    s3d.transform(sleeve, ry=90)
    return sleeve
