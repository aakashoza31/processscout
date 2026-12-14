import math

import sand3d as s3d


def slotted_link_alone():
    b0 = slotted_link_body()
    return s3d.assembly("slotted_link_alone", b0)


def slotted_link_body():
    return s3d.group(
        "slotted_link_body",
        s3d.transform(slotted_link("slotted_link"), x=0, y=0, z=56.93, rx=0, ry=0, rz=0),
    )


def slotted_link(
    name,
    w=11.43,
    d=10.16,
    h=113.4,
    radius=2.54,
    pitch=12.7,
    bore=7.62,
    web=3.81,
    gap=4.32,
    datum=-3.38,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    body = s3d.at(body, x=-0.2, z=0.2)
    body = channel(body, w, h, web, gap)
    body = face_slots(body, bore, pitch, d, datum)
    body = face_holes(body, bore, pitch, d, datum, radius)
    return body


def channel(body, w, h, web, gap):
    tool = s3d.extrude("channel", s3d.rect(2 * w, gap), h, both=True)
    tool = s3d.at(tool, x=-0.2 + w / 2 - web - w, z=0.2 + web)
    return s3d.cut(body, tool)


def face_slots(body, bore, pitch, d, datum):
    tool = s3d.extrude("slots", s3d.slot(pitch + bore, bore), d * 2, both=True)
    tool = s3d.at(tool, rz=90)
    frames = s3d.grid(1, 2, 0, 3 * pitch, on=s3d.Frame(origin=(-0.2, 0, datum), normal=(0, -1, 0)))
    return s3d.cut(body, s3d.at(tool, on=frames))


def face_holes(body, bore, pitch, d, datum, radius):
    frame = s3d.Frame(origin=(-0.2, -d / 2, datum), normal=(0, -1, 0))
    s3d.hole(body, bore, on=s3d.grid(1, 3, 0, 3 * pitch, on=frame))
    top = s3d.Frame(origin=(-0.2, -d / 2, datum + 4 * pitch + radius), normal=(0, -1, 0))
    s3d.hole(body, radius * 2.5, on=top)
    return body
