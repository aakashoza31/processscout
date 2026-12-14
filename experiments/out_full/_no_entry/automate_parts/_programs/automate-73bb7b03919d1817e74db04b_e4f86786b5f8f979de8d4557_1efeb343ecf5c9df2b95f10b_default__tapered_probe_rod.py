import math

import sand3d as s3d


def tapered_probe_rod_alone():
    b0 = tapered_probe_rod_body()
    return s3d.assembly("tapered_probe_rod_alone", b0)


def tapered_probe_rod_body():
    return s3d.group(
        "tapered_probe_rod_body",
        s3d.transform(tapered_probe_rod("tapered_probe_rod"), x=0, y=0, z=1.1, rx=0, ry=0, rz=0),
    )


def tapered_probe_rod(name, d=2.2, length=100, taper=0.11):
    rod = s3d.extrude(name, s3d.circle(d), length, taper=taper, both=True)
    return s3d.at(rod, rx=90)
