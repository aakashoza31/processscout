import math

import sand3d as s3d


def base_alone():
    b0 = base_body()
    return s3d.assembly("base_alone", b0)


def base_body():
    return s3d.group(
        "base_body",
        s3d.transform(base("base"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def base(name, w=127, d=76.2, h=38.1):
    lower_h = h * 2 / 3
    lower = s3d.at(s3d.extrude(name, s3d.rect(w, d), lower_h, both=True), z=-h / 6)
    upper_w = w * 0.3
    upper_h = h / 3
    upper = s3d.at(
        s3d.extrude("raised end", s3d.rect(upper_w, d), upper_h, both=True), x=w * 0.35, z=h / 3
    )
    s3d.join(lower, upper)
    s3d.hole(lower, 20.32, on=s3d.local(lower, x=-46.99, y=0.13, z=0), depth=25.4)
    return lower
