import sand3d as s3d


def rotary_linkage():
    fixed_link = fixed_link_body()
    rotating_link = link(fixed_link, "rotating_link", x=6.54, y=4.34, z=47.33, rx=-0.01, ry=-0.01)
    return s3d.assembly("rotary_linkage", fixed_link, rotating_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_link = s3d.at(rotating_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_link, frame, kind="continuous")
    return rotating_link


def fixed_link_body():
    pivot_link_1 = pivot_link("pivot_link_1")
    pivot_link_1 = s3d.transform(pivot_link_1, x=13.22, y=0, z=70.98, rx=0, ry=-0.01, rz=-62.04)
    return s3d.group("fixed_link", pivot_link_1)


def rotating_link_body(name):
    rotating_link_piece = pivot_link(f"{name}_piece")
    rotating_link_piece = s3d.transform(rotating_link_piece, x=-6.97, y=3.87, z=-23.65, rx=180, ry=0, rz=180)
    return s3d.group(name, rotating_link_piece)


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
    web = rounded_pad(name, cross_end - tab_end, width, low_h, radius, (cross_end + tab_end) / 2, 0, bottom)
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
