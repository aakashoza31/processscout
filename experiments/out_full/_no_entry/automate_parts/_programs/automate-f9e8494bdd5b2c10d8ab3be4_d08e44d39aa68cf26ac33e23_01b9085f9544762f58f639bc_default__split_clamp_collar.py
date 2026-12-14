import math

import sand3d as s3d


def split_clamp_collar_alone():
    b0 = split_clamp_collar_body()
    return s3d.assembly("split_clamp_collar_alone", b0)


def split_clamp_collar_body():
    return s3d.group(
        "split_clamp_collar_body",
        s3d.transform(split_clamp_collar("split_clamp_collar"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def split_clamp_collar(
    name,
    outer_d=60.49,
    bore_d=50.49,
    upper_d=56.49,
    height=13,
    flange_h=5,
    hole_d=2,
    hole_pitch=53.47,
    hole_len=3.02,
):
    r = outer_d / 2
    ri = bore_d / 2
    ru = upper_d / 2
    z0 = -height / 2
    shoulder = z0 + flange_h
    profile = [(ri, z0), (r, z0), (r, shoulder), (ru, shoulder), (ru, height / 2), (ri, height / 2)]
    collar = s3d.revolve(name, profile)
    frames = [s3d.Frame((x, 0, 2.47), normal=(0, 1, 0)) for x in (-hole_pitch / 2, hole_pitch / 2)]
    s3d.hole(collar, hole_d, on=frames, depth=hole_len)
    return collar
