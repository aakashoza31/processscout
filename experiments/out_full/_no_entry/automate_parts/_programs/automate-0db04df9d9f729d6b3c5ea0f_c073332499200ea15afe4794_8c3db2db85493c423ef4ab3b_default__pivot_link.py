import math

import sand3d as s3d


def pivot_link_alone():
    b0 = pivot_link_body()
    return s3d.assembly("pivot_link_alone", b0)


def pivot_link_body():
    return s3d.group(
        "pivot_link_body",
        s3d.transform(pivot_link("pivot_link"), x=0, y=0, z=23.65, rx=0, ry=0, rz=0),
    )


def pivot_link(
    name,
    length=203.64,
    width=93.42,
    thickness=47.3,
    radius=5,
    web_top=-0.61,
    shoulder=28.26,
    cross_end=40.89,
    tab_end=-56.83,
    bore_d=38.98,
    tab_width=66.28,
    arm_width=45.57,
):
    bottom = -thickness / 2
    low_h = web_top - bottom
    web = rounded_pad(
        name, cross_end - tab_end, width, low_h, radius, (cross_end + tab_end) / 2, 0, bottom
    )
    tab = rounded_pad(
        "tongue",
        tab_end + length / 2,
        tab_width,
        low_h,
        radius,
        (tab_end - length / 2) / 2,
        -2.19,
        bottom,
    )
    cross = rounded_pad(
        "crossbar",
        cross_end - shoulder,
        width,
        thickness,
        radius,
        (cross_end + shoulder) / 2,
        0,
        bottom,
    )
    arm = rounded_pad(
        "arm",
        length / 2 - shoulder,
        arm_width,
        thickness,
        radius,
        (length / 2 + shoulder) / 2,
        -3.295,
        bottom,
    )
    ramp = web_ramp(shoulder, width, web_top, 29.39, 30)
    s3d.join(web, tab, cross, arm, ramp)
    s3d.hole(web, bore_d, on=(-6.97, -3.87))
    s3d.hole(web, 30.07, on=(-length / 2, 0.86))
    return web


def rounded_pad(name, w, d, h, r, x, y, z):
    pad = s3d.box(name, w, d, h)
    s3d.fillet(pad, r)
    return s3d.at(pad, x=x, y=y, z=z)


def web_ramp(end, width, low, axis_z, r):
    wedge = s3d.extrude("scoop", s3d.rect(end - 0.26, axis_z - low), width, both=True)
    s3d.at(wedge, rx=90, x=(end + 0.26) / 2, z=(axis_z + low) / 2)
    s3d.hole(wedge, r * 2, on=s3d.Frame((0.26, -width / 2, axis_z), normal=(0, 1, 0)))
    return wedge
