import math

import sand3d as s3d


def right_inner_spacer_alone():
    b0 = right_inner_spacer_body()
    return s3d.assembly("right_inner_spacer_alone", b0)


def right_inner_spacer_body():
    return s3d.group(
        "right_inner_spacer_body",
        s3d.transform(right_inner_spacer("right_inner_spacer"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def right_inner_spacer(
    name, w=101.6, length=203.2, t=12.7, opening_length=44.45, top_center=14.2875, slope=67.5
):
    plate = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    return inclined_opening(plate, w - 2 * t, t, opening_length, top_center, slope)


def inclined_opening(plate, width, thickness, length, top_center, slope):
    drift = math.tan(math.radians(slope))
    upper = thickness
    lower = -thickness
    upper_y = top_center - (upper - thickness / 2) * drift
    lower_y = top_center - (lower - thickness / 2) * drift
    outline = s3d.poly(
        [
            (upper_y - length / 2, upper),
            (lower_y - length / 2, lower),
            (lower_y + length / 2, lower),
            (upper_y + length / 2, upper),
        ]
    )
    return s3d.pocket(
        plate, outline, depth=width, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0))
    )
