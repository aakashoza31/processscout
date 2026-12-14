import math

import sand3d as s3d


def aperture_panel_alone():
    b0 = aperture_panel_body()
    return s3d.assembly("aperture_panel_alone", b0)


def aperture_panel_body():
    return s3d.group(
        "aperture_panel_body",
        s3d.transform(aperture_panel("aperture_panel"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def aperture_panel(
    name,
    w=342.9,
    h=381,
    t=25.4,
    bore_d=260.35,
    rim=12.7,
    top_half=66.675,
    shoulder=114.3,
    pin_d=19.05,
    pin_y=-152.4,
):
    x = w / 2 - rim
    dx = x - top_half
    dy = h / 2 - shoulder
    diagonal = math.hypot(dx, dy)
    upper_x = top_half + rim * (dx - diagonal) / dy
    upper_y = shoulder + rim * (dy - diagonal) / dx
    flange = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, shoulder),
            (x, shoulder),
            (top_half, h / 2),
            (-top_half, h / 2),
            (-x, shoulder),
            (-w / 2, shoulder),
        ]
    )
    panel = s3d.extrude(name, flange, rim / 2)
    crown = s3d.poly(
        [
            (-x, -h / 2 + rim),
            (x, -h / 2 + rim),
            (x, upper_y),
            (upper_x, h / 2 - rim),
            (-upper_x, h / 2 - rim),
            (-x, upper_y),
        ]
    )
    raised = s3d.at(s3d.extrude("raised", crown, rim / 2), z=rim / 2)
    s3d.join(panel, raised)
    aperture(panel, bore_d, t, rim)
    locating_pins(panel, x, pin_y, pin_d, t / 2)
    return panel


def aperture(panel, diameter, separation, height):
    s3d.pocket(
        panel,
        s3d.slot(diameter + 2 * separation, diameter),
        depth=height,
        on=s3d.Frame((0, 0, height)).turn(rz=90),
    )


def locating_pins(panel, x, y, diameter, length):
    pin = s3d.at(s3d.cylinder("pin", diameter, length), x=x, y=y, z=-length)
    s3d.chamfer(pin, length / 5, edges="bottom")
    other = s3d.transform(s3d.copy(pin), mirror="x")
    s3d.join(panel, pin, other)
