import math

import sand3d as s3d


def horizontal_carriage_bracket_alone():
    b0 = horizontal_carriage_bracket_body()
    return s3d.assembly("horizontal_carriage_bracket_alone", b0)


def horizontal_carriage_bracket_body():
    return s3d.group(
        "horizontal_carriage_bracket_body",
        s3d.transform(
            horizontal_carriage_bracket("horizontal_carriage_bracket"),
            x=0,
            y=0,
            z=20,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def horizontal_carriage_bracket(
    name, w=56.43, d=27.5, h=40, t=5, hole_d=5.25, lean=15, slot_pitch=30
):
    xr = w / 2
    yweb = t / 4
    ytop = yweb + t
    ymin = -d / 2
    cx = -xr + t / 2
    cy = d / 2 - t / 2
    nx = math.cos(math.radians(lean))
    ny = math.sin(math.radians(lean))
    tipx = cx + t / 2 * nx
    tipy = cy + t / 2 * ny
    innerx = tipx + (tipy - ytop) * math.tan(math.radians(lean))
    footx = cx - t / 2 * nx + (cy - t / 2 * ny - yweb) * math.tan(math.radians(lean))
    web_profile = s3d.poly(
        [
            (xr, ymin),
            (xr, ytop),
            (innerx, ytop),
            (tipx, tipy),
            s3d.arc(center=(cx, cy), r=t / 2, start=lean, end=180 + lean),
            (footx, yweb),
            (xr - t, yweb),
            (xr - t, ymin),
        ]
    )
    part = s3d.at(s3d.extrude(name, web_profile, h), z=-h / 2)
    lowerx = cx - t / 2 * nx + (cy - t / 2 * ny - ymin) * math.tan(math.radians(lean))
    base_profile = s3d.poly(
        [
            (xr, ymin),
            (xr, ytop),
            (innerx, ytop),
            (tipx, tipy),
            s3d.arc(center=(cx, cy), r=t / 2, start=lean, end=180 + lean),
            (lowerx, ymin),
        ]
    )
    base = s3d.at(s3d.extrude("base", base_profile, t), z=-h / 2)
    base = base_clearance(base, xr - t, t, yweb, ymin, footx, lean)
    part = s3d.join(part, base)
    part = web_slot(part, hole_d, xr - 2 * t, slot_pitch, ytop)
    return flange_holes(part, hole_d, t, xr, -t * 0.75, h / 2)


def base_clearance(ob, xright, t, ytop, ymin, left, lean):
    bottom = ymin + t
    r = t / 2
    cx = xright - r
    lx = left + t / math.cos(math.radians(lean))
    profile = s3d.poly(
        [
            (xright, ytop),
            (lx, ytop),
            (lx + (ytop - bottom) * math.tan(math.radians(lean)), bottom),
            (cx, bottom),
            s3d.arc(center=(cx, bottom + r), r=r, start=270, end=360),
            (xright, ytop),
        ]
    )
    return s3d.pocket(ob, profile)


def web_slot(ob, diam, right, pitch, y):
    frame = s3d.Frame((right - pitch / 2, y, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(ob, s3d.slot(pitch + diam, diam), on=frame)


def flange_holes(ob, diam, t, x, y, pitch):
    frame = s3d.Frame((x, y, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(ob, diam, depth=t, on=s3d.grid(1, 2, 0, pitch, on=frame))
