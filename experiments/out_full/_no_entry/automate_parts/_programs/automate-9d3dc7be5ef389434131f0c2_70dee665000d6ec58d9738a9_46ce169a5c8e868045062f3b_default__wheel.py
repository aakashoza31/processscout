import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=70.71, rx=0, ry=0, rz=0),
    )


def wheel(
    name,
    w=135.04,
    t=10,
    d=141.42,
    groove_d=104.2,
    groove_r=4,
    lip=2.7,
    bore_d=8,
    radial_d=5,
    radial_depth=64.4,
    y_offset=-0.0619,
):
    part = s3d.extrude(name, s3d.circle(d), t, both=True)
    limit = s3d.extrude("flats", s3d.rect(w, d), t, both=True)
    part = s3d.intersect(part, limit)
    part = s3d.at(part, rx=90, y=y_offset)
    part = annular_groove(part, groove_d / 2, groove_r, t / 2 + y_offset, lip)
    s3d.hole(part, bore_d, on=s3d.Frame(origin=(0, t / 2 + y_offset, 0), normal=(0, 1, 0)))
    radial_bores(part, w, y_offset, radial_d, radial_depth)
    return part


def annular_groove(part, radius, rounding, front, lip):
    shoulder = front - lip
    profile = s3d.poly(
        [
            (radius - rounding, front + rounding),
            (radius - rounding, shoulder),
            s3d.arc(center=(radius, shoulder), r=rounding, start=180, end=360),
            (radius + rounding, front + rounding),
        ]
    )
    tool = s3d.revolve("annular groove", profile)
    tool = s3d.at(tool, rx=-90)
    return s3d.cut(part, tool)


def radial_bores(part, width, y, diameter, depth):
    s3d.hole(part, diameter, depth=depth, on=s3d.Frame(origin=(width / 2, y, 0), normal=(1, 0, 0)))
    s3d.hole(
        part, diameter, depth=depth, on=s3d.Frame(origin=(-width / 2, y, 0), normal=(-1, 0, 0))
    )
    return part
