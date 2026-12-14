import math

import sand3d as s3d


def carriage_bracket_alone():
    b0 = carriage_bracket_body()
    return s3d.assembly("carriage_bracket_alone", b0)


def carriage_bracket_body():
    return s3d.group(
        "carriage_bracket_body",
        s3d.transform(carriage_bracket("carriage_bracket"), x=0, y=0, z=56.7, rx=0, ry=0, rz=0),
    )


def carriage_bracket(
    name,
    width=22.86,
    depth=101.6,
    height=113.41,
    channel_wall=5.461,
    channel_height=56.261,
    upright_width=40.64,
    upright_wall=5.08,
    cap=6.35,
    window_height=50.8,
    pin_d=1.27,
):
    base_top = -height / 2 + channel_height
    body = s3d.at(s3d.extrude(name, s3d.rect(width, depth), channel_height), z=-height / 2)
    body = channel_opening(body, width - 2 * channel_wall, channel_height - channel_wall, depth)
    upright = s3d.at(
        s3d.extrude("upright", s3d.rect(width, upright_width), height / 2 - base_top), z=base_top
    )
    upright = window_opening(
        upright,
        width,
        upright_width - 2 * upright_wall,
        window_height,
        height / 2 - cap - window_height,
    )
    body = s3d.join(body, upright)
    return pin_hole(body, pin_d, upright_width, upright_wall, height / 2 - cap - window_height / 2)


def channel_opening(ob, gap, rise, length):
    return s3d.pocket(ob, s3d.rect(gap, length), depth=rise, on=s3d.bbox(ob, "-Z"))


def window_opening(ob, width, gap, rise, bottom):
    tool = s3d.at(s3d.extrude("window", s3d.rect(width * 2, gap), rise), z=bottom)
    return s3d.cut(ob, tool)


def pin_hole(ob, diameter, span, wall, elevation):
    frame = s3d.Frame((0, -span / 2, elevation), (0, -1, 0))
    return s3d.hole(ob, diameter, depth=wall, on=frame)
