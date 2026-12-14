import math

import sand3d as s3d


def upright_post_alone():
    b0 = upright_post_body()
    return s3d.assembly("upright_post_alone", b0)


def upright_post_body():
    return s3d.group(
        "upright_post_body",
        s3d.transform(upright_post("upright_post"), x=0, y=0, z=712.47, rx=0, ry=0, rz=0),
    )


def upright_post(name, width=127, depth=127, height=1424.94):
    stem_w = width / 5
    stem_d = depth * 2 / 5
    foot_h = height / 15
    head_d = stem_d
    head_z = height / 2 - 25.4
    foot = s3d.revolve(
        name + "_foot",
        [
            (0, -height / 2),
            (width / 2, -height / 2),
            (width * 0.42, -height / 2 + foot_h * 0.3),
            (stem_d / 2, -height / 2 + foot_h),
            (0, -height / 2 + foot_h),
        ],
    )
    stem = s3d.at(
        s3d.extrude(name + "_stem", s3d.circle(stem_d), height - foot_h - head_d / 2, both=True),
        x=-stem_w / 2,
    )
    stem = s3d.at(stem, z=foot_h / 2 - head_d / 4)
    lug = s3d.at(s3d.cylinder(name + "_lug", head_d, stem_w), x=-stem_w / 2, z=head_z, ry=90)
    neck = s3d.at(
        s3d.extrude(name + "_neck", s3d.rect(stem_w, stem_d), head_d / 2),
        x=-stem_w / 2,
        z=head_z - head_d / 2,
    )
    post = s3d.join(foot, stem, lug, neck)
    drill = s3d.Frame((-stem_w / 2, 0, head_z), normal=(1, 0, 0))
    s3d.hole(post, 25.4, on=drill, depth=stem_w)
    return post
