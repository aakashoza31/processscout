import math

import sand3d as s3d


def channel_base_alone():
    b0 = channel_base_body()
    return s3d.assembly("channel_base_alone", b0)


def channel_base_body():
    return s3d.group(
        "channel_base_body",
        s3d.transform(channel_base("channel_base"), x=0, y=0, z=19.34, rx=0, ry=0, rz=0),
    )


def channel_base(
    name,
    length=148.33,
    width=37.9,
    height=33.5,
    wall=2.4,
    radius=12.4,
    web_top=11.83,
    web_bottom=9.43,
    axis_z=-2.97,
    upper_outer=8.95,
    upper_inner=7.35,
    lower_inner=6.55,
):
    top = height - 14.17
    bottom = top - height
    r = width / 2
    outline = s3d.poly(
        [
            (-upper_outer, top),
            (-upper_inner, top),
            (-upper_inner, web_top),
            (upper_inner, web_top),
            (upper_inner, top),
            (upper_outer, top),
            (upper_outer, web_top),
            (r - radius + wall, web_bottom),
            (r - radius + wall, axis_z),
            s3d.arc(center=(r, axis_z), r=radius - wall, start=180, end=270),
            (r, bottom),
            (r - radius / 2, bottom),
            s3d.arc(center=(r, axis_z), r=radius, start=240, end=180),
            (lower_inner, web_bottom),
            (-lower_inner, web_bottom),
            (-lower_inner, axis_z),
            s3d.arc(center=(-r, axis_z), r=radius, start=0, end=-60),
            (-r, bottom),
            (-r, axis_z - radius + wall),
            s3d.arc(center=(-r, axis_z), r=radius - wall, start=270, end=360),
            (-upper_outer, web_top),
        ]
    )
    base = s3d.extrude(
        name, outline, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    end_details(base, length, upper_outer, wall, bottom, top, web_top)
    side_pads(base, 26, upper_outer, web_top, axis_z)
    mounting_holes(base, length, width, bottom)
    return base


def end_details(base, length, half_width, t, bottom, top, web_top):
    setback = 9
    tool = s3d.at(
        s3d.box("rail setback", setback, half_width * 2 + t, top - web_top),
        on=s3d.grid(2, 1, length - setback),
        z=web_top,
    )
    s3d.cut(base, tool)
    cap = s3d.at(
        s3d.box("closed end", t, half_width * 2, top - bottom), x=length / 2 - t / 2, z=bottom
    )
    s3d.join(base, cap)
    cap = s3d.at(
        s3d.box("bored end", t, half_width * 2, web_top - bottom), x=-length / 2 + t / 2, z=bottom
    )
    s3d.hole(cap, 12.6, on=s3d.Frame(origin=(-length / 2, 0.05, -6.27), normal=(-1, 0, 0)))
    s3d.join(base, cap)
    barrel = s3d.at(
        s3d.extrude("hinge", s3d.circle(8.8), half_width * 2, both=True),
        x=-length / 2 + 6,
        z=5.83,
        rx=90,
    )
    s3d.join(base, barrel)
    s3d.hole(base, 4, on=s3d.Frame(origin=(-length / 2 + 6, -half_width, 5.83), normal=(0, -1, 0)))


def side_pads(base, pad_length, half_width, top, axis_z):
    pad = s3d.at(
        s3d.box("side pad", pad_length, 1.4, top - axis_z),
        x=pad_length / 2,
        y=half_width + 0.5,
        z=axis_z,
    )
    s3d.join(base, pad, s3d.transform(s3d.copy(pad), mirror="y"))


def mounting_holes(base, length, width, bottom):
    s3d.hole(base, 4, on=s3d.grid(2, 2, length / 2, width - 9.6).move(z=bottom))
