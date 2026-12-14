import math

import sand3d as s3d


def printer_mount_alone():
    b0 = printer_mount_body()
    return s3d.assembly("printer_mount_alone", b0)


def printer_mount_body():
    return s3d.group(
        "printer_mount_body",
        s3d.transform(printer_mount("printer_mount"), x=0, y=0, z=270, rx=0, ry=0, rz=0),
    )


def printer_mount(name, width=460, depth=20, height=540, rail=60):
    bar_h = 20
    rail_h = height - 2 * bar_h
    bar = s3d.extrude("bar", s3d.rect(width, depth), bar_h, both=True)
    top = s3d.at(s3d.copy(bar), z=height / 2 - bar_h / 2)
    bottom = s3d.at(s3d.copy(bar), z=-height / 2 + bar_h / 2)
    s3d.delete(bar)
    upright = s3d.extrude("upright", s3d.rect(rail, depth), rail_h, both=True)
    offset = (width - rail) / 2 - 40
    left = s3d.at(s3d.copy(upright), x=-offset)
    right = s3d.at(s3d.copy(upright), x=offset)
    s3d.delete(upright)
    return s3d.join(top, bottom, left, right)
