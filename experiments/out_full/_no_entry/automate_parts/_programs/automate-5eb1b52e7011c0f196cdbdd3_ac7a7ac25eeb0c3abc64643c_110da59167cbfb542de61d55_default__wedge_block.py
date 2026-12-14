import math

import sand3d as s3d


def wedge_block_alone():
    b0 = wedge_block_body()
    return s3d.assembly("wedge_block_alone", b0)


def wedge_block_body():
    return s3d.group(
        "wedge_block_body",
        s3d.transform(wedge_block("wedge_block"), x=0, y=0, z=34.92, rx=0, ry=0, rz=0),
    )


def wedge_block(name, width=128.4, depth=117.21, height=69.85):
    outline = s3d.poly(
        [(-width / 2, -depth / 2), (width * 0.32, depth / 2), (width / 2, -depth * 0.28)]
    )
    prism = s3d.extrude(name, outline, height)
    return s3d.at(prism, z=-height / 2)
