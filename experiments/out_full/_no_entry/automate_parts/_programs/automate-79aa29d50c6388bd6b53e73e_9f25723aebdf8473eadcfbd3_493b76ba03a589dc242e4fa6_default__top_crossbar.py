import math

import sand3d as s3d


def top_crossbar_alone():
    b0 = top_crossbar_body()
    return s3d.assembly("top_crossbar_alone", b0)


def top_crossbar_body():
    return s3d.group(
        "top_crossbar_body",
        s3d.transform(top_crossbar("top_crossbar"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def top_crossbar(name, width=355.6, depth=25.4, height=152.4):
    leg = (width - (width - 50.8)) / 2
    beam_h = height - 127
    beam = s3d.at(
        s3d.extrude("beam", s3d.rect(width, depth), beam_h, both=True), z=height / 2 - beam_h / 2
    )
    post = s3d.extrude("post", s3d.rect(leg, depth), height - beam_h, both=True)
    post = s3d.at(post, x=width / 2 - leg / 2, z=-(height - beam_h) / 2 + height / 2 - beam_h)
    other = s3d.transform(s3d.copy(post), mirror="x")
    return s3d.join(beam, post, other)
