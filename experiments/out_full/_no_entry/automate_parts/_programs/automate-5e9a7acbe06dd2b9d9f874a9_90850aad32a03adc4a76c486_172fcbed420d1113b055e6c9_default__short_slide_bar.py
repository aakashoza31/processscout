import math

import sand3d as s3d


def short_slide_bar_alone():
    b0 = short_slide_bar_body()
    return s3d.assembly("short_slide_bar_alone", b0)


def short_slide_bar_body():
    return s3d.group(
        "short_slide_bar_body",
        s3d.transform(short_slide_bar("short_slide_bar"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def short_slide_bar(name, length=180, width=30, height=50, rebate=10):
    bar = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    end_rebates(bar, length, width, rebate)
    return bar


def end_rebates(bar, length, width, rebate):
    frames = s3d.grid(2, 1, length - rebate, on=bar.face("top").move(y=-(width - rebate) / 2))
    s3d.pocket(bar, s3d.rect(rebate, rebate), on=frames)
