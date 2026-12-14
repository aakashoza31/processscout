import math

import sand3d as s3d


def perforated_upright_alone():
    b0 = perforated_upright_body()
    return s3d.assembly("perforated_upright_alone", b0)


def perforated_upright_body():
    return s3d.group(
        "perforated_upright_body",
        s3d.transform(
            perforated_upright("perforated_upright"), x=0, y=0, z=76.26, rx=0, ry=0, rz=0
        ),
    )


def perforated_upright(name, w=12.7, d=13.07, h=152.52):
    post = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(post, 4.5, on=s3d.local(post, y=0.04, z=62.97, ry=90))
    s3d.hole(post, 4.83, on=s3d.local(post, y=-0.22, z=50.93, ry=90))
    s3d.hole(post, 5.16, on=s3d.local(post, y=0.04, z=39.41, ry=90))
    s3d.hole(post, 5.47, on=s3d.local(post, y=0.3, z=25.54, ry=90))
    return post
