import math

import sand3d as s3d


def slotted_deck_alone():
    b0 = slotted_deck_body()
    return s3d.assembly("slotted_deck_alone", b0)


def slotted_deck_body():
    return s3d.group(
        "slotted_deck_body",
        s3d.transform(slotted_deck("slotted_deck"), x=0, y=0, z=2.38, rx=0, ry=0, rz=0),
    )


def slotted_deck(name, w=136.53, d=139.7, t=4.76, hole_d=6.35, pitch=54.81):
    shoulder = d / 2 - hole_d
    notch = shoulder / 3
    hx = w / 2
    hy = d / 2
    p = s3d.poly(
        [
            (-hx, -shoulder),
            (-shoulder, -shoulder),
            (-shoulder, -hy),
            (-shoulder + hole_d, -shoulder),
            (shoulder - hole_d, -shoulder),
            (shoulder, -hy),
            (shoulder, -shoulder),
            (hx, -shoulder),
            (hx, -notch),
            (shoulder, -notch),
            (shoulder, notch),
            (hx, notch),
            (hx, shoulder),
            (shoulder, shoulder),
            (shoulder, hy),
            (shoulder - hole_d, shoulder),
            (-shoulder + hole_d, shoulder),
            (-shoulder, hy),
            (-shoulder, shoulder),
            (-hx, shoulder),
            (-hx, notch),
            (-shoulder, notch),
            (-shoulder, -notch),
            (-hx, -notch),
        ]
    )
    plate = s3d.extrude(name, p, t, both=True)
    mounting_holes(plate, hole_d, pitch)
    diagonal_slots(plate, hole_d, shoulder, t)
    return plate


def mounting_holes(plate, diameter, radius):
    offset = diameter * 1.5
    reach = math.sqrt(radius**2 - offset**2)
    angle = math.degrees(math.atan2(offset, reach))
    s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=angle))
    s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=-angle))


def diagonal_slots(plate, diameter, shoulder, t):
    inner = diameter * 1.5
    outer = shoulder - inner
    center = (inner + outer) / 2
    step = (outer - inner) / 3
    for level in range(3):
        length = (outer - inner - level * step) * math.sqrt(2) + diameter
        tool = s3d.extrude("diagonal_slot", s3d.slot(length, diameter), t * 2, both=True)
        frames = s3d.ring(4, center * math.sqrt(2), start=45)
        if level:
            tools = s3d.at(tool, on=frames, y=level * step / math.sqrt(2))
            s3d.cut(plate, tools)
            tool = s3d.extrude("diagonal_slot", s3d.slot(length, diameter), t * 2, both=True)
            tools = s3d.at(tool, on=frames, y=-level * step / math.sqrt(2))
        else:
            tools = s3d.at(tool, on=frames)
        s3d.cut(plate, tools)
