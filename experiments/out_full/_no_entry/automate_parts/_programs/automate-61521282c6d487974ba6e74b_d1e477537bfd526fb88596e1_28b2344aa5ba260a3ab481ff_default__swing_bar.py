import math

import sand3d as s3d


def swing_bar_alone():
    b0 = swing_bar_body()
    return s3d.assembly("swing_bar_alone", b0)


def swing_bar_body():
    return s3d.group(
        "swing_bar_body",
        s3d.transform(swing_bar("swing_bar"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def swing_bar(name, length=447.68, width=47.63, thickness=25.4):
    main_length = length - 2 * 19.05 - 6.35
    main_width = width - 9.525
    lower_offset = -width / 2 + 9.525
    bar = s3d.at(s3d.extrude(name, s3d.rect(main_length, main_width), thickness, both=True), y=4.76)
    left = s3d.at(
        s3d.extrude("left_tab", s3d.rect(19.05, 9.525), thickness, both=True),
        x=-length / 2 + 19.05 / 2,
        y=lower_offset,
    )
    right_neck = s3d.at(
        s3d.extrude("right_neck", s3d.rect(6.35, 9.525), thickness, both=True),
        x=length / 2 - 19.05 - 6.35 / 2,
        y=lower_offset,
    )
    end = s3d.at(
        s3d.extrude("end_tab", s3d.rect(19.05, 9.525), thickness / 2, both=True),
        x=length / 2 - 19.05 / 2,
        y=lower_offset,
        z=-thickness / 4,
    )
    s3d.join(bar, left, right_neck, end)
    s3d.hole(bar, 6.35, on=(length / 2 - 4.76, -19.05), depth=thickness)
    return bar
