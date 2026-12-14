import math

import sand3d as s3d


def idler_crank_alone():
    b0 = idler_crank_body()
    return s3d.assembly("idler_crank_alone", b0)


def idler_crank_body():
    return s3d.group(
        "idler_crank_body",
        s3d.transform(idler_crank("idler_crank"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def idler_crank(name, w=240, d=160, t=25, bore_d=100):
    radius = d / 2
    center_x = -w / 2 + radius
    round_end = s3d.extrude("round_end", s3d.circle(d), t, both=True)
    round_end = s3d.at(round_end, x=center_x)
    extension_w = w - radius
    extension = s3d.extrude("extension", s3d.rect(extension_w, d), t, both=True)
    extension = s3d.at(extension, x=center_x + extension_w / 2)
    plate = s3d.join(round_end, extension)
    s3d.hole(plate, bore_d, on=(center_x, 0))
    return plate
