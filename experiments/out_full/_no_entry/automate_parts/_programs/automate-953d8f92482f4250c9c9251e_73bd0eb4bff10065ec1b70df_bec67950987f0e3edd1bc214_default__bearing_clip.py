import math

import sand3d as s3d


def bearing_clip_alone():
    b0 = bearing_clip_body()
    return s3d.assembly("bearing_clip_alone", b0)


def bearing_clip_body():
    return s3d.group(
        "bearing_clip_body",
        s3d.transform(bearing_clip("bearing_clip"), x=0, y=0, z=55.35, rx=0, ry=0, rz=0),
    )


def bearing_clip(name, width=26.43, depth=20, height=110.7, bore_d=42.85, outer_d=52.85):
    radius = outer_d / 2
    spacing = (height - outer_d) / 2
    lip = width / 2
    web = outer_d - bore_d
    upper = half_disc(name, radius, depth, lip, spacing)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    bridge = s3d.extrude(name + "_web", s3d.rect(web, depth), spacing * 2, both=True)
    bridge = s3d.at(bridge, x=lip - web / 2)
    result = s3d.join(upper, lower, bridge)
    bore_frame = s3d.Frame((lip, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    result = s3d.hole(result, bore_d, on=s3d.grid(1, 2, 0, spacing * 2, on=bore_frame))
    return result


def half_disc(name, radius, depth, lip, spacing):
    outline = s3d.poly(
        [(lip, spacing + radius), s3d.arc(center=(lip, spacing), r=radius, start=90, end=270)]
    )
    return s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
