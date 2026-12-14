import math

import sand3d as s3d


def guide_cover_alone():
    b0 = guide_cover_body()
    return s3d.assembly("guide_cover_alone", b0)


def guide_cover_body():
    return s3d.group(
        "guide_cover_body",
        s3d.transform(guide_cover("guide_cover"), x=0, y=0, z=6.99, rx=0, ry=0, rz=0),
    )


def guide_cover(
    name,
    length=45.73,
    width=7.93,
    height=13.97,
    bore_d=5.08,
    main_length=42.58,
    bore_y=0.37,
    bore_z=2.58,
    tongue_bottom=-5.63,
    tongue_top=-2.04,
    tongue_y=0.92,
    tongue_width=2.88,
    socket_width=1.80,
    socket_bottom=-5.14,
    socket_top=-2.40,
):
    extension = length - main_length
    body = s3d.extrude(name, s3d.rect(main_length, width), height, both=True)
    body = s3d.at(body, x=extension / 2)
    body = round_roof(body, bore_d / 2)
    body = axial_bore(body, bore_d, bore_y, bore_z, length)
    tongue = locating_tab(
        extension, tongue_width, tongue_bottom, tongue_top, socket_width, socket_bottom, socket_top
    )
    tongue = s3d.at(tongue, x=-length / 2 + extension / 2, y=tongue_y)
    return s3d.join(body, tongue)


def round_roof(body, radius):
    return s3d.fillet(body, radius, edges="top")


def axial_bore(body, diameter, y, z, length):
    return s3d.hole(body, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)))


def locating_tab(length, width, bottom, top, socket_width, socket_bottom, socket_top):
    tab = s3d.at(s3d.extrude("tab", s3d.rect(length, width), top - bottom), z=bottom)
    return s3d.pocket(
        tab,
        s3d.rect(socket_top - socket_bottom, socket_width),
        on=s3d.Frame((-length / 2, 0, (socket_top + socket_bottom) / 2), normal=(-1, 0, 0)),
        depth=length,
    )
