import math

import sand3d as s3d


def support_block_alone():
    b0 = support_block_body()
    return s3d.assembly("support_block_alone", b0)


def support_block_body():
    return s3d.group(
        "support_block_body",
        s3d.transform(support_block("support_block"), x=0, y=0, z=232, rx=0, ry=0, rz=0),
    )


def support_block(name, w=830, d=500, h=464):
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = s3d.shell(outer, 18)
    s3d.hole(
        body,
        240,
        depth=18,
        on=[
            s3d.local(body, x=w / 2, y=d * 0.21, z=h * 87 / 464, ry=90),
            s3d.local(body, x=w / 2, y=-d * 0.21, z=-h * 87 / 464, ry=90),
        ],
    )
    return body
