import math

import sand3d as s3d


def male_connector_alone():
    b0 = male_connector_body()
    return s3d.assembly("male_connector_alone", b0)


def male_connector_body():
    return s3d.group(
        "male_connector_body",
        s3d.transform(male_connector("male_connector"), x=0, y=0, z=13.75, rx=0, ry=0, rz=0),
    )


def male_connector(
    name, w=16, d=26.9, h=27.5, wall=2, base_h=16, nose_h=11.5, pitch=4, bore=2.5, lip_depth=2.5
):
    shift = -0.7
    end_y = -6.95
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d - 1.4, r=wall), base_h), y=shift, z=-h / 2)
    base = socket_cavity(base, w - 2 * wall, d - 1.4 - 2 * wall, base_h - 3.2, wall, shift, -h / 2)
    lip = s3d.at(
        s3d.extrude("key", s3d.rect(w - 3 * wall, 2 * wall, chamfer=wall / 2), lip_depth),
        y=d / 2 - wall,
        z=h / 2 - nose_h - lip_depth,
    )
    base = s3d.join(base, lip)
    shroud = s3d.at(
        s3d.extrude("shroud", nose_outline(pitch / 2, end_y, pitch), nose_h), z=h / 2 - nose_h
    )
    inner = s3d.at(
        s3d.extrude("inside", nose_outline(pitch / 2, end_y, pitch - 1), nose_h), z=h / 2 - nose_h
    )
    shroud = s3d.cut(shroud, inner)
    base = s3d.join(base, shroud)
    frames = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, end_y + pitch, h / 2 - nose_h)))
    tubes = s3d.at(s3d.cylinder("sockets", 3.6, nose_h), on=frames)
    last = s3d.at(
        s3d.cylinder("socket", 3.6, nose_h), x=pitch / 2, y=end_y + 3 * pitch, z=h / 2 - nose_h
    )
    base = s3d.join(base, tubes, last)
    base = s3d.hole(
        base,
        bore,
        on=s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, end_y + pitch, h / 2))),
        depth=nose_h + 3.2,
    )
    base = s3d.hole(
        base, bore, on=s3d.Frame((pitch / 2, end_y + 3 * pitch, h / 2)), depth=nose_h + 3.2
    )
    return base


def socket_cavity(ob, width, length, depth, radius, y, z):
    tool = s3d.at(s3d.extrude("socket_cavity", s3d.rect(width, length, r=radius), depth), y=y, z=z)
    return s3d.cut(ob, tool)


def nose_outline(x, y, radius):
    return s3d.poly(
        [
            (-x, y - radius),
            (x, y - radius),
            s3d.arc(center=(x, y), r=radius, start=270, end=360),
            (x + radius, y + 3 * 2 * x),
            s3d.arc(center=(x, y + 3 * 2 * x), r=radius, start=0, end=135),
            (-x - radius / 2**0.5, y + 2 * 2 * x + radius / 2**0.5),
            s3d.arc(center=(-x, y + 2 * 2 * x), r=radius, start=135, end=180),
            (-x - radius, y),
            s3d.arc(center=(-x, y), r=radius, start=180, end=270),
        ]
    )
