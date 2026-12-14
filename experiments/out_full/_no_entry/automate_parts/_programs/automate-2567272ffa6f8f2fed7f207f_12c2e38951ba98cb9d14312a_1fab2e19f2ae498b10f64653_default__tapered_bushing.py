import math

import sand3d as s3d


def tapered_bushing_alone():
    b0 = tapered_bushing_body()
    return s3d.assembly("tapered_bushing_alone", b0)


def tapered_bushing_body():
    return s3d.group(
        "tapered_bushing_body",
        s3d.transform(tapered_bushing("tapered_bushing"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def tapered_bushing(name, length=19, bore_d=38, rim_d=70, small_d=42.14, inner_end_d=66):
    half = length / 2
    left_outer = small_d / 2
    left_inner = bore_d / 2
    right_outer = rim_d / 2
    right_inner = inner_end_d / 2
    taper_run = right_outer - left_outer
    inner_run = right_inner - left_inner
    outer_end = -half + taper_run
    inner_start = half - inner_run
    profile = [
        (left_inner, -half),
        (left_outer, -half),
        (right_outer, outer_end),
        (right_outer, half),
        (right_inner, half),
        (left_inner, inner_start),
    ]
    body = s3d.revolve(name, profile)
    return s3d.at(body, ry=90)
