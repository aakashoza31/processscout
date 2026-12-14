import math

import sand3d as s3d


def press_ram_alone():
    b0 = press_ram_body()
    return s3d.assembly("press_ram_alone", b0)


def press_ram_body():
    return s3d.group(
        "press_ram_body",
        s3d.transform(press_ram("press_ram"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def press_ram(name, d=106, length=80, top_d=86):
    profile = [
        (0, -length / 2 - (d - top_d) / 2),
        (d / 2, -length / 2 - (d - top_d) / 2),
        (d / 2, length / 2),
        (top_d / 2, length / 2 + (d - top_d) / 2),
        (0, length / 2 + (d - top_d) / 2),
    ]
    ram = s3d.revolve(name, profile)
    return ram
