import math

import sand3d as s3d


def cutter_handle_alone():
    b0 = cutter_handle_body()
    return s3d.assembly("cutter_handle_alone", b0)


def cutter_handle_body():
    return s3d.group(
        "cutter_handle_body",
        s3d.transform(cutter_handle("cutter_handle"), x=0, y=0, z=32.88, rx=0, ry=0, rz=0),
    )


def cutter_handle(name, w=87, t=5, h=65.75):
    halfw = w / 2
    halfh = h / 2
    nose = 28.5
    # Rounded polygon stations approximate the broad heel and tapered rounded nose.
    plate = s3d.extrude(
        name,
        s3d.poly(
            [
                (-halfw, -4),
                (-halfw, 4),
                (-42, 15),
                (-38, 27),
                (-34, halfh),
                (-25, 32),
                (-15, 28),
                (0, 23),
                (18, 18),
                (nose, 15),
                (38, 10),
                (43.5, 4),
                (43.5, -4),
                (38, -10),
                (nose, -15),
                (18, -18),
                (0, -23),
                (-15, -28),
                (-25, -32),
                (-34, -halfh),
                (-38, -27),
                (-42, -15),
            ],
            fillet=4,
        ),
        t,
        both=True,
    )
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, 10, on=s3d.local(plate, nose, 0, 0))
    # Curved radial slot, with a wider rounded opening at each end.
    slot = s3d.extrude(
        "slot",
        s3d.poly(
            [
                (-20, -25),
                (-16, -24),
                (-19, -16),
                (-22, -8),
                (-24, 0),
                (-22, 8),
                (-19, 16),
                (-16, 24),
                (-20, 25),
                (-24, 17),
                (-27, 8),
                (-29, 0),
                (-27, -8),
                (-24, -17),
            ],
            fillet=1.5,
        ),
        t + 2,
        both=True,
    )
    slot = s3d.at(slot, rx=90)
    s3d.cut(plate, slot)
    return plate
