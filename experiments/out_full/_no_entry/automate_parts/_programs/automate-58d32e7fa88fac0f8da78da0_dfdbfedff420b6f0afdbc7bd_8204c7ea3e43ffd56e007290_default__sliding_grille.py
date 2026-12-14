import math

import sand3d as s3d


def sliding_grille_alone():
    b0 = sliding_grille_body()
    return s3d.assembly("sliding_grille_alone", b0)


def sliding_grille_body():
    return s3d.group(
        "sliding_grille_body",
        s3d.transform(sliding_grille("sliding_grille"), x=0, y=0, z=31.5, rx=0, ry=0, rz=0),
    )


def sliding_grille(
    name,
    w=169.76,
    t=8,
    h=62.99,
    panel_w=147.62,
    skin=1.27,
    lip=0.51,
    rail=3.555,
    slot_w=5.72,
    pitch=13.85,
    tab_h=7.62,
    tab_top=27.09,
    finger_w=4.57,
    finger_pitch=11.1,
):
    panel_x = (w - panel_w) / 2
    front = t / 2
    back = front - lip - skin
    panel = s3d.at(
        s3d.extrude(name, s3d.rect(panel_w, h), skin, both=True),
        rx=90,
        x=panel_x,
        y=back + skin / 2,
    )
    grille_openings(panel, slot_w, h - 2 * rail, pitch, -54.11 + slot_w / 2, front)
    edge = s3d.at(
        s3d.extrude("edge", s3d.rect(panel_w, rail), lip, both=True),
        rx=90,
        x=panel_x,
        y=front - lip / 2,
        z=(h - rail) / 2,
    )
    lower = s3d.transform(s3d.copy(edge), mirror="z")
    s3d.join(panel, edge, lower)
    tab_w = w - panel_w
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(tab_w, tab_h), skin + lip, both=True),
        rx=90,
        x=-w / 2 + tab_w / 2,
        y=(back + front) / 2,
        z=tab_top - tab_h / 2,
    )
    s3d.join(panel, tab)
    latch_fingers(
        panel, finger_w, finger_pitch, -w / 2 + tab_w / 2, back, -t / 2, tab_top - tab_h, tab_h
    )
    return panel


def grille_openings(panel, width, height, pitch, first, front):
    frame = s3d.Frame((first + pitch * 9 / 2, front, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(panel, s3d.rect(width, height), on=s3d.grid(10, 1, pitch, on=frame))


def latch_fingers(panel, width, pitch, x, back, tip, z, height):
    radius = width / 2
    outline = s3d.poly(
        [
            (-radius, back),
            (-radius, tip + radius),
            s3d.arc(center=(0, tip + radius), r=radius, start=180, end=360),
            (radius, back),
        ]
    )
    finger = s3d.at(s3d.extrude("finger", outline, height), z=z)
    fingers = s3d.at(finger, on=s3d.grid(2, 1, pitch, on=s3d.Frame((x, 0, 0))))
    return s3d.join(panel, fingers)
