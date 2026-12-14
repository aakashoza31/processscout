import math

import sand3d as s3d


def vise_base_alone():
    b0 = vise_base_body()
    return s3d.assembly("vise_base_alone", b0)


def vise_base_body():
    return s3d.group(
        "vise_base_body",
        s3d.transform(vise_base("vise_base"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def vise_base(name, w=100, d=60, h=50):
    base = s3d.extrude(name, s3d.rect(w, d), h / 2, both=True)
    s3d.at(base, z=-h / 4)
    jaw = s3d.at(s3d.extrude("jaw", s3d.rect(w / 5, d), h, both=True), x=-2 * w / 5)
    s3d.join(base, jaw)
    return base
