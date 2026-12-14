import math

import sand3d as s3d


def pipe_clamp_half_alone():
    b0 = pipe_clamp_half_body()
    return s3d.assembly("pipe_clamp_half_alone", b0)


def pipe_clamp_half_body():
    return s3d.group(
        "pipe_clamp_half_body",
        s3d.transform(pipe_clamp_half("pipe_clamp_half"), x=0, y=0, z=64, rx=0, ry=0, rz=0),
    )


def pipe_clamp_half(name, width=30, outer_d=260, inner_d=250):
    radius = outer_d / 2
    inner_radius = inner_d / 2
    center_z = -66
    foot_t = 5
    foot_len = (309.97 - outer_d) / 2
    band = s3d.revolve(
        name + "_band",
        [
            (inner_radius, -width / 2),
            (radius, -width / 2),
            (radius, width / 2),
            (inner_radius, width / 2),
        ],
        angle=180,
    )
    band = s3d.at(band, rx=90, z=center_z)
    foot = s3d.extrude(name + "_foot", s3d.rect(foot_len, width), foot_t, both=True)
    foot = s3d.at(foot, z=center_z + foot_t / 2)
    foot = s3d.at(foot, x=radius + foot_len / 2)
    other = s3d.transform(s3d.copy(foot), mirror="x")
    return s3d.join(band, foot, other)
