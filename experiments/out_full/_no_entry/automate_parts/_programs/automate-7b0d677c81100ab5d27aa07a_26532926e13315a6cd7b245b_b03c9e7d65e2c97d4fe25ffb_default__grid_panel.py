import math

import sand3d as s3d


def grid_panel_alone():
    b0 = grid_panel_body()
    return s3d.assembly("grid_panel_alone", b0)


def grid_panel_body():
    return s3d.group(
        "grid_panel_body",
        s3d.transform(grid_panel("grid_panel"), x=0, y=0, z=22.43, rx=0, ry=0, rz=0),
    )


def grid_panel(name, width=152.4, depth=152.4, height=44.87, bar=6.35, pin_height=8.89, pin_d=4.76):
    pitch_x = (width - bar) / 3
    pitch_y = (depth - bar) / 3
    bottom = -height / 2
    xrails = s3d.at(
        s3d.extrude(name, s3d.rect(width, bar), bar), on=s3d.grid(1, 4, 0, pitch_y).move(z=bottom)
    )
    yrails = s3d.at(
        s3d.extrude("yrail", s3d.rect(bar, depth), bar),
        on=s3d.grid(4, 1, pitch_x, 0).move(z=bottom),
    )
    uprights = s3d.at(
        s3d.extrude("upright", s3d.rect(bar, bar), height - bar - pin_height),
        on=s3d.grid(4, 4, pitch_x, pitch_y).move(z=bottom + bar),
    )
    panel = s3d.join(xrails[0], xrails[1:], yrails, uprights)
    return locating_pin(
        panel, pin_d, pin_height, (width - bar) / 2, -(depth - bar) / 2, height / 2 - pin_height
    )


def locating_pin(panel, diameter, length, x, y, z):
    pin = s3d.at(s3d.cylinder("pin", diameter, length), x=x, y=y, z=z)
    return s3d.join(panel, pin)
