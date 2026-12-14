import math

import sand3d as s3d


def chain_link_alone():
    b0 = chain_link_body()
    return s3d.assembly("chain_link_alone", b0)


def chain_link_body():
    return s3d.group(
        "chain_link_body",
        s3d.transform(chain_link("chain_link"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def chain_link(name, w=20, length=28, h=16, bore=3.2, knuckle=6, socket=9, recess=6, corner=1):
    radius = h / 4
    pitch = length / 2 - radius
    base = s3d.at(s3d.box(name, w, 2 * pitch, h / 2), z=-h / 2)
    base = s3d.join(base, s3d.box("lug", w / 2, w / 2, h / 2))
    base = knuckles(base, w, pitch, radius, knuckle, bore)
    base = sockets(base, w, pitch, radius, knuckle, socket)
    return underside(base, h, recess, corner)


def knuckles(ob, w, pitch, radius, span, bore):
    center = s3d.Frame((0, -pitch, -radius), (1, 0, 0))
    end = s3d.at(s3d.extrude("center_knuckle", s3d.circle(radius * 2), span, both=True), on=center)
    frames = s3d.grid(2, px=w - span, on=s3d.Frame((0, pitch, -radius))).turn(ry=90)
    ends = s3d.at(s3d.extrude("outer_knuckle", s3d.circle(radius * 2), span, both=True), on=frames)
    ob = s3d.join(ob, end, ends)
    ob = s3d.hole(ob, bore, on=center)
    return s3d.hole(ob, bore, on=frames)


def sockets(ob, w, pitch, radius, span, diameter):
    ob = s3d.hole(
        ob, diameter, on=s3d.Frame((w / 2, -pitch, -radius), (1, 0, 0)), depth=(w - span) / 2
    )
    ob = s3d.hole(
        ob, diameter, on=s3d.Frame((-w / 2, -pitch, -radius), (-1, 0, 0)), depth=(w - span) / 2
    )
    return s3d.hole(
        ob,
        diameter,
        on=s3d.Frame(((w - 2 * span) / 2, pitch + radius / 4, -radius), (1, 0, 0)),
        depth=w - 2 * span,
    )


def underside(ob, h, recess, corner):
    half = recess / 2
    bottom = -h / 2
    profile = s3d.poly(
        [
            (-half - corner, bottom),
            s3d.arc(center=(-half - corner, bottom + corner), r=corner, start=270, end=360),
            (-half, -half),
            (half, -half),
            (half, bottom + corner),
            s3d.arc(center=(half + corner, bottom + corner), r=corner, start=180, end=270),
        ]
    )
    tool = s3d.extrude("underside_recess", profile, recess, on=s3d.Frame((-half, 0, 0), (1, 0, 0)))
    return s3d.cut(ob, tool)
