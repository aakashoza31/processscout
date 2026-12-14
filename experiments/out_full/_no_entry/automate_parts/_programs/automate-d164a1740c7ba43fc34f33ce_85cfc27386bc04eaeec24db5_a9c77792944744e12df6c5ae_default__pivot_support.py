import math

import sand3d as s3d


def pivot_support_alone():
    b0 = pivot_support_body()
    return s3d.assembly("pivot_support_alone", b0)


def pivot_support_body():
    return s3d.group(
        "pivot_support_body",
        s3d.transform(pivot_support("pivot_support"), x=0, y=0, z=3000, rx=0, ry=0, rz=0),
    )


def pivot_support(name, length=12000, depth=6000, height=6000, bore_d=6000, side_slope=0.30 / 0.95):
    half = length / 2
    rise = height / 2
    low = rise / 2
    radius = bore_d / 2
    centre = low + radius
    inset = height * side_slope
    angle = math.degrees(math.asin((centre - rise) / radius))
    profile = s3d.poly(
        [
            (-half, -rise),
            (half, -rise),
            (half - (low + rise) * side_slope, low),
            (0, low),
            s3d.arc(center=(0, centre), r=radius, start=270, end=180 + angle),
            (-half + inset, rise),
        ]
    )
    return s3d.extrude(name, profile, depth, both=True, on=s3d.Frame(normal=(0, -1, 0)))
