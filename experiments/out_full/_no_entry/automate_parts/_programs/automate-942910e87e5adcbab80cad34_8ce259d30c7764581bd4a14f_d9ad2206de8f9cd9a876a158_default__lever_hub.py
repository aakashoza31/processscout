import math

import sand3d as s3d


def lever_hub_alone():
    b0 = lever_hub_body()
    return s3d.assembly("lever_hub_alone", b0)


def lever_hub_body():
    return s3d.group(
        "lever_hub_body",
        s3d.transform(lever_hub("lever_hub"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def lever_hub(
    name,
    width=101.6,
    depth=57.15,
    height=152.4,
    corner=8.89,
    tab_d=38.1,
    tab_t=5.08,
    tab_pitch=71.12,
    tab_z_pitch=88.9,
    shoulder_y=6.61,
    crown_x=32.33,
):
    back = -depth / 2 + tab_d / 2
    top = depth / 2
    profile = s3d.poly(
        [
            (-width / 2, back),
            (width / 2, back),
            (width / 2, shoulder_y),
            s3d.arc(center=(width / 2 - corner, shoulder_y), r=corner, start=0, end=36),
            s3d.arc(center=(crown_x, top - corner), r=corner, start=36, end=90),
            (-crown_x, top),
            s3d.arc(center=(-crown_x, top - corner), r=corner, start=90, end=144),
            s3d.arc(center=(-width / 2 + corner, shoulder_y), r=corner, start=144, end=180),
        ]
    )
    solid = s3d.extrude(name, profile, height, both=True)
    tabs = tab_pattern(solid, tab_d, tab_t, tab_pitch, tab_z_pitch, back)
    return s3d.join(solid, tabs)


def tab_pattern(host, diameter, thickness, pitch, z_pitch, y):
    tool = s3d.at(s3d.extrude("tab", s3d.circle(diameter), thickness, both=True), ry=90)
    plane = s3d.local(host, 0, y, 0, 90, 0, 0)
    return s3d.at(tool, on=s3d.grid(2, 2, pitch, z_pitch, on=plane))
