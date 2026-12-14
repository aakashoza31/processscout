import math

import sand3d as s3d


def female_receptacle_alone():
    b0 = female_receptacle_body()
    return s3d.assembly("female_receptacle_alone", b0)


def female_receptacle_body():
    return s3d.group(
        "female_receptacle_body",
        s3d.transform(female_receptacle("female_receptacle"), x=0, y=0, z=8.53, rx=0, ry=0, rz=0),
    )


def female_receptacle(
    name,
    w=16,
    d=25.5,
    h=16.5,
    corner=3,
    pitch=4,
    island_r=2.75,
    gap=1.75,
    roof=5,
    bore=2.2,
    socket=3.8,
    tab=1.4,
    zdatum=0.12,
):
    ztop = h / 2 + zdatum
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True),
        y=(d / 2 - 3 * pitch) / 3,
        z=zdatum,
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(w - 2 * corner, tab + corner), roof),
        y=d / 2 + (d / 2 - 3 * pitch) / 3 + (tab - corner) / 2,
        z=ztop - roof,
    )
    body = s3d.join(body, tongue)
    body = underside(body, pitch, island_r, gap, h - roof, ztop - h)
    body = contacts(body, pitch, bore, socket, roof, h, ztop)
    return body


def outline(pitch, radius):
    a = pitch / 2
    q = radius / math.sqrt(2)
    return s3d.poly(
        [
            (-a - radius, -pitch - a),
            s3d.arc(center=(-a, -pitch - a), r=radius, start=180, end=270),
            (a, -pitch - a - radius),
            s3d.arc(center=(a, -pitch - a), r=radius, start=270, end=360),
            (a + radius, pitch + a),
            s3d.arc(center=(a, pitch + a), r=radius, start=0, end=135),
            (-a - q, a + q),
            s3d.arc(center=(-a, a), r=radius, start=135, end=180),
        ]
    )


def underside(ob, pitch, radius, gap, depth, bottom):
    outside = s3d.at(s3d.extrude("recess", outline(pitch, radius + gap), depth), z=bottom)
    inside = s3d.at(s3d.extrude("core", outline(pitch, radius), depth + gap), z=bottom - gap / 2)
    tool = s3d.cut(outside, inside)
    return s3d.cut(ob, tool)


def contacts(ob, pitch, bore, socket, roof, height, top):
    frames = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, -pitch / 2, top)))
    extra = s3d.Frame((pitch / 2, pitch * 1.5, top))
    ob = s3d.hole(ob, bore, on=frames)
    ob = s3d.hole(ob, bore, on=extra)
    lower = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, -pitch / 2, top - roof)))
    ob = s3d.hole(ob, socket, depth=height - roof, on=lower)
    return s3d.hole(
        ob, socket, depth=height - roof, on=s3d.Frame((pitch / 2, pitch * 1.5, top - roof))
    )
