import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=65.92, rx=0, ry=0, rz=0),
    )


def part_b(name, w=249.42, t=25, h=131.83):
    animal = s3d.at(s3d.extrude(name, side_outline(w, h), t, both=True), rx=90, x=-3.4)
    return eye_bore(animal, 10, 48.99, 8.11)


def side_outline(w, h):
    # Digitised smooth side contour; coordinates are millimetres in the side view.
    back = [(-120, 34), (-115, 40), (-100, 45), (-70, 48), (-40, 44), (-15, 43)]
    # Crown and sloping nose are a continuous measured freeform curve.
    crown = [
        (-15, 43),
        (-13, 46),
        (-18, 55),
        (-18, 58),
        (-4, 56),
        (13, 59),
        (14, 50),
        (15, 44),
        (24, 45),
        (53, 55),
        (76, 61),
        (89, 61),
        (96, 52),
        (108, 37),
        (120, 22),
        (121, 16),
        (116, 12),
        (105, 10),
    ]
    # Return around the hanging tail, then along the belly.
    tail = [
        (105, 10),
        (108, -5),
        (109, -20),
        (105, -37),
        (99, -51),
        (92, -60),
        (89, -60),
        (90, -39),
        (92, -17),
        (90, -7),
        (84, -1),
        (67, 0),
        (43, -1),
        (23, -1),
        (13, -4),
        (12, -12),
        (14, -24),
    ]
    outline = s3d.poly(
        [
            (-120, 14),
            (-120, 34),
            s3d.spline(back),
            s3d.spline(crown),
            s3d.spline(tail),
            (14, -65.17),
            (-14, -65.17),
            (-14, -27.17),
            (-57, -27.17),
            (-57, -65.17),
            (-84, -65.17),
            (-84, -27.17),
            s3d.spline(
                [(-84, -27.17), (-99, -28), (-110, -24), (-117, -16), (-120, -6), (-120, 14)]
            ),
        ]
    )
    return outline


def eye_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)))
