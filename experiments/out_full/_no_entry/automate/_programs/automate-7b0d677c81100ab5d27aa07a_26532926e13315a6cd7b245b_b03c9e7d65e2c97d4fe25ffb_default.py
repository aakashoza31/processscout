import math
import sand3d as s3d


def folding_grid_rack():
    fixed_panel = fixed_panel_body()
    swinging_panel = panel(fixed_panel, "swinging_panel", x=73.07, y=-73, z=35.99)
    return s3d.assembly("folding_grid_rack", fixed_panel, swinging_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_panel = s3d.at(swinging_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_panel, frame, kind="continuous")
    return swinging_panel


def fixed_panel_body():
    grid_panel_1 = s3d.transform(grid_panel("grid_panel_1"), x=0.04, y=0.02, z=71.13, rx=0, ry=0, rz=0)
    hinge_pin_piece = s3d.transform(hinge_pin("hinge_pin"), x=73.07, y=-73, z=45.14, rx=0, ry=0, rz=0)
    return s3d.group("fixed_panel", grid_panel_1, hinge_pin_piece)


def swinging_panel_body(name):
    piece = s3d.transform(grid_panel(f"{name}_piece"), x=-73.02, y=73.03, z=-13.55, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def grid_panel(name, width=152.4, depth=152.4, height=44.87, bar=6.35, pin_height=8.89, pin_d=4.76):
    pitch_x = (width - bar) / 3
    pitch_y = (depth - bar) / 3
    bottom = -height / 2
    xrails = s3d.at(s3d.extrude(name, s3d.rect(width, bar), bar), on=s3d.grid(1, 4, 0, pitch_y).move(z=bottom))
    yrails = s3d.at(
        s3d.extrude("yrail", s3d.rect(bar, depth), bar),
        on=s3d.grid(4, 1, pitch_x, 0).move(z=bottom),
    )
    uprights = s3d.at(
        s3d.extrude("upright", s3d.rect(bar, bar), height - bar - pin_height),
        on=s3d.grid(4, 4, pitch_x, pitch_y).move(z=bottom + bar),
    )
    panel = s3d.join(xrails[0], xrails[1:], yrails, uprights)
    return locating_pin(panel, pin_d, pin_height, (width - bar) / 2, -(depth - bar) / 2, height / 2 - pin_height)


def locating_pin(panel, diameter, length, x, y, z):
    pin = s3d.at(s3d.cylinder("pin", diameter, length), x=x, y=y, z=z)
    return s3d.join(panel, pin)


def hinge_pin(name, width=6.35, depth=6.35, height=18.29, bore_d=4.95, upper_bore_d=5.13, shaft_d=5.08):
    body_h = 12.7
    body_z = -2.79
    body = s3d.at(s3d.extrude(name, s3d.rect(width, depth), body_h, both=True), z=body_z)
    lower_bore = s3d.at(s3d.extrude("lower_bore", s3d.circle(bore_d), 5.21, both=True), z=-6.54)
    upper_bore = s3d.at(s3d.extrude("upper_bore", s3d.circle(upper_bore_d), 3.94, both=True), z=-1.97)
    s3d.cut(body, lower_bore, upper_bore)
    stem = s3d.at(s3d.thread("thread", shaft_d, 5.08, 1.0), z=3.56)
    s3d.join(body, stem)
    return body
