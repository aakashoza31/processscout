import math

import sand3d as s3d


def press_ram_alone():
    b0 = press_ram_body()
    return s3d.assembly("press_ram_alone", b0)


def press_ram_body():
    return s3d.group(
        "press_ram_body",
        s3d.transform(press_ram("press_ram"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def press_ram(name, length=152.4, depth=12.7, height=19.05):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch_width = 19.05
    notch_center = -53.975
    notch_depth = height / 2 + 0.83
    notch = s3d.at(
        s3d.extrude("step relief", s3d.rect(notch_width, depth), notch_depth, both=True),
        x=notch_center,
        z=(height / 2 - 0.83) / 2,
    )
    s3d.cut(bar, notch)
    s3d.hole(bar, 6.4, on=s3d.local(bar, x=61.77, y=0, z=0.17, rx=90))
    return bar
