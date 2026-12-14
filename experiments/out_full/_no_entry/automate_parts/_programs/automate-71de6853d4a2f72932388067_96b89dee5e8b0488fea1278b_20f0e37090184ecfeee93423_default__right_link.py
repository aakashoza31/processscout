import math

import sand3d as s3d


def right_link_alone():
    b0 = right_link_body()
    return s3d.assembly("right_link_alone", b0)


def right_link_body():
    return s3d.group(
        "right_link_body",
        s3d.transform(right_link("right_link"), x=0, y=0, z=80.62, rx=0, ry=0, rz=0),
    )


def right_link(
    name,
    width=143.75,
    thickness=5,
    height=161.24,
    tab_width=40,
    tab_height=15,
    web=10,
    slope=47,
    small_bore=2,
    large_bore=3.12,
):
    half = width / 2
    half_h = height / 2
    shoulder = half_h - tab_height
    angle = math.radians(slope)
    end_x = half - web * math.sin(angle)
    end_z = -half_h + web * math.cos(angle)
    inside_x = half + (end_z - shoulder) / math.tan(angle)
    outline = [
        (-half, half_h),
        (-half + tab_width, half_h),
        (-half + tab_width, shoulder),
        (inside_x, shoulder),
        (half, end_z),
        (end_x, -half_h),
        (-half, shoulder),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    plate = link_bore(plate, small_bore, 29.01, -34.73)
    return link_bore(plate, large_bore, -19.81, 17.6)


def link_bore(part, diameter, x, z):
    return s3d.hole(part, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
