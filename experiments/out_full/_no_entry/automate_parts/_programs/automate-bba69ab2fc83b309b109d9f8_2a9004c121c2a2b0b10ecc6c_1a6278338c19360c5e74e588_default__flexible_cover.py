import math

import sand3d as s3d


def flexible_cover_alone():
    b0 = flexible_cover_body()
    return s3d.assembly("flexible_cover_alone", b0)


def flexible_cover_body():
    return s3d.group(
        "flexible_cover_body",
        s3d.transform(flexible_cover("flexible_cover"), x=0, y=0, z=4.74, rx=0, ry=0, rz=0),
    )


def flexible_cover(name, width=123.5, length=206.2, thickness=9.47):
    half = length / 2
    bottom_z = -thickness / 2
    top_z = bottom_z + 3
    plan = [(-half, width), (half, width)]
    top = [
        (-half, top_z),
        (-half * 0.72, top_z + 2),
        (-half * 0.46, top_z + 4),
        (-half * 0.22, top_z + 5.5),
        (0, top_z + 6.47),
        (half * 0.24, top_z + 5),
        (half * 0.55, top_z + 3),
        (half, top_z + 3),
    ]
    bottom = [(-half, bottom_z), (half, bottom_z)]
    cover = s3d.body(name, plan, top, bottom)
    groove = s3d.at(
        s3d.box("groove", width * 0.10, length, thickness), x=width * 0.22, z=top_z + 0.8
    )
    groove2 = s3d.transform(s3d.copy(groove), mirror="x")
    s3d.cut(cover, groove, groove2)
    return cover
