import math

import sand3d as s3d


def magnet_alone():
    b0 = magnet_body()
    return s3d.assembly("magnet_alone", b0)


def magnet_body():
    return s3d.group(
        "magnet_body",
        s3d.transform(magnet("magnet"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def magnet(name, width=16.5, depth=32, height=13, radius=10):
    r = depth / 2
    back = width - r
    cx = -width / 2 + back
    bottom = -height / 2
    shoulder = height / 2 - radius
    profile = s3d.poly(
        [
            (0, bottom),
            (r, bottom),
            (r, shoulder),
            s3d.arc(center=(r - radius, shoulder), r=radius, start=0, end=90),
            (0, height / 2),
        ]
    )
    cap = s3d.at(s3d.revolve(name, profile), x=cx)
    cap = s3d.split(cap, s3d.Frame((cx, 0, 0), normal=(1, 0, 0)), keep="above")
    section = s3d.poly(
        [
            (-r, bottom),
            (r, bottom),
            (r, shoulder),
            s3d.arc(center=(r - radius, shoulder), r=radius, start=0, end=90),
            (-r + radius, height / 2),
            s3d.arc(center=(-r + radius, shoulder), r=radius, start=90, end=180),
        ]
    )
    slab = s3d.extrude("back", section, back)
    slab = s3d.transform(slab, x=-width / 2, rx=90, rz=90)
    return s3d.join(cap, slab)
