import math

import sand3d as s3d


def clevis_bracket_alone():
    b0 = clevis_bracket_body()
    return s3d.assembly("clevis_bracket_alone", b0)


def clevis_bracket_body():
    return s3d.group(
        "clevis_bracket_body",
        s3d.transform(clevis_bracket("clevis_bracket"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def clevis_bracket(name, w=44.45, d=19.05, h=44.45, bore=3.17, pin=6.35, gap=7.62, slot_h=25.4):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = clevis_slot(body, w, gap, h, slot_h)
    body = bracket_bores(body, w, d, h, bore, pin)
    return body


def clevis_slot(body, w, gap, h, slot_h):
    tool = s3d.extrude("clevis slot", s3d.rect(w, gap), slot_h)
    return s3d.cut(body, s3d.at(tool, z=-h / 2))


def bracket_bores(body, w, d, h, bore, pin):
    s3d.hole(body, pin, on=s3d.Frame((0, 0, h / 2), normal=(0, 0, 1)))
    cheek = s3d.Frame((0, d / 2, 0), normal=(0, 1, 0))
    s3d.hole(body, pin, on=cheek)
    mounting = s3d.Frame((0, d / 2, -h / 2 + pin / 2), normal=(0, 1, 0))
    s3d.hole(body, bore, on=s3d.grid(2, 1, w - pin, on=mounting))
    return body
