import math

import sand3d as s3d


def platform_upright_alone():
    b0 = platform_upright_body()
    return s3d.assembly("platform_upright_alone", b0)


def platform_upright_body():
    return s3d.group(
        "platform_upright_body",
        s3d.transform(platform_upright("platform_upright"), x=0, y=0, z=531, rx=0, ry=0, rz=0),
    )


def platform_upright(name, width=400, depth=475, height=1062):
    plate_t = 12
    tube_d = 25
    bore_d = 22
    tube_h = height - plate_t
    base = s3d.extrude(name, s3d.rect(width, depth), plate_t, both=True)
    base = s3d.at(base, z=-height / 2 + plate_t / 2)
    post_y = depth / 2 - 30
    post_z = -height / 2 + plate_t
    post = s3d.at(s3d.cylinder("post", tube_d, tube_h), y=post_y, z=post_z)
    s3d.join(base, post)
    s3d.hole(base, bore_d, depth=tube_h, on=base.face("top").move(y=post_y))
    return base
