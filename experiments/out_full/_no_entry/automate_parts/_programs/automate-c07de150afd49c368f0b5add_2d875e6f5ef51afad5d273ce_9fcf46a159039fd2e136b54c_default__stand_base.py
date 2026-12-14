import math

import sand3d as s3d


def stand_base_alone():
    b0 = stand_base_body()
    return s3d.assembly("stand_base_alone", b0)


def stand_base_body():
    return s3d.group(
        "stand_base_body",
        s3d.transform(stand_base("stand_base"), x=0, y=0, z=660.49, rx=0, ry=0, rz=0),
    )


def stand_base(
    name,
    width=111.1,
    depth=53.79,
    height=131.9,
    foot_t=6.35,
    post_d=22.23,
    bore_d=15.88,
    flat_spacing=12.7,
    datum=-3.9,
    taper=1.4,
):
    bottom = -height / 2 + datum
    foot = s3d.at(s3d.extrude(name, s3d.ellipse(width, depth), foot_t), z=bottom)
    post = s3d.at(
        s3d.extrude("post", s3d.circle(post_d), height - foot_t, taper=taper), z=bottom + foot_t
    )
    lip = s3d.at(s3d.cone("lip", bore_d, foot_t, d2=post_d), z=bottom + height - foot_t)
    body = s3d.join(foot, post, lip)
    return hollow_post(body, bore_d, flat_spacing, bottom + foot_t, height - foot_t)


def hollow_post(ob, diameter, flats, base, length):
    tool = s3d.cylinder("opening", diameter, length + 1)
    clip = s3d.box("flats", diameter, flats, length + 1)
    tool = s3d.intersect(tool, clip)
    return s3d.cut(ob, s3d.at(tool, z=base))
