import math

import sand3d as s3d


def perforated_post_alone():
    b0 = perforated_post_body()
    return s3d.assembly("perforated_post_alone", b0)


def perforated_post_body():
    return s3d.group(
        "perforated_post_body",
        s3d.transform(perforated_post("perforated_post"), x=0, y=0, z=36.52, rx=0, ry=0, rz=0),
    )


def perforated_post(name, width=19.05, height=73.03, bore=2.54):
    radius = width / 2
    shaft_h = height - radius
    shaft_z = (height - shaft_h) / 2
    shaft = s3d.at(s3d.extrude(name + "_shaft", s3d.circle(width), shaft_h, both=True), z=shaft_z)
    ball = s3d.at(s3d.sphere(name + "_end", width), z=-height / 2)
    post = s3d.join(shaft, ball)
    top = s3d.bbox(post, "+Z")
    s3d.hole(post, bore, depth=bore, on=top.move(x=-3.17, y=5.08))
    s3d.hole(post, bore, depth=bore, on=top.move(x=-3.17, y=-5.08))
    s3d.hole(post, 5.08, depth=bore, on=top.move(x=-3.17))
    return post
