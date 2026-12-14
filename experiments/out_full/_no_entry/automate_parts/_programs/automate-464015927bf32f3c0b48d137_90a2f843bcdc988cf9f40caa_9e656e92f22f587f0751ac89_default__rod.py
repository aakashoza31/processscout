import math

import sand3d as s3d


def rod_alone():
    b0 = rod_body()
    return s3d.assembly("rod_alone", b0)


def rod_body():
    return s3d.group(
        "rod_body",
        s3d.transform(rod("rod"), x=0, y=0, z=10.04, rx=0, ry=0, rz=0),
    )


def rod(name, d=17.39, length=130, bore_d=6.76, count=32):
    radius = d / 2
    root = radius - 0.8
    pitch = length / count
    prof = [(0, -length / 2), (radius, -length / 2)]
    for k in range(count):
        center = -length / 2 + (k + 0.5) * pitch
        prof.extend(
            [
                (radius, center - pitch * 0.30),
                (root, center - pitch * 0.08),
                (root, center + pitch * 0.08),
                (radius, center + pitch * 0.30),
            ]
        )
    prof.extend([(radius, length / 2), (0, length / 2)])
    body = s3d.revolve(name, prof)
    s3d.hole(body, bore_d)
    return s3d.at(body, rx=90)
