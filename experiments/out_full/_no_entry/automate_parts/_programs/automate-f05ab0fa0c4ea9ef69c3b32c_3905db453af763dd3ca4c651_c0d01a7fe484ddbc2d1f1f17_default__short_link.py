import math

import sand3d as s3d


def short_link_alone():
    b0 = short_link_body()
    return s3d.assembly("short_link_alone", b0)


def short_link_body():
    return s3d.group(
        "short_link_body",
        s3d.transform(short_link("short_link"), x=0, y=0, z=11.38, rx=0, ry=0, rz=0),
    )


def short_link(name, width=6, thickness=2, length=22.75, upper_d=3.5, small_bore=2, large_bore=3):
    lower_r = width / 2
    upper_r = upper_d / 2
    bottom = -length / 2 + lower_r
    top = length / 2 - upper_r
    a = math.degrees(math.asin((lower_r - upper_r) / (top - bottom)))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, top), r=upper_r, start=a, end=180 - a),
            s3d.arc(center=(0, bottom), r=lower_r, start=180 - a, end=360 + a),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    drill_eyes(plate, small_bore, large_bore, top, bottom)
    return s3d.transform(plate, rx=90)


def drill_eyes(plate, small_bore, large_bore, top, bottom):
    s3d.hole(plate, small_bore, on=(0, top))
    s3d.hole(plate, large_bore, on=(0, bottom))
