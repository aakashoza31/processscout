import math

import sand3d as s3d


def arch_handle_alone():
    b0 = arch_handle_body()
    return s3d.assembly("arch_handle_alone", b0)


def arch_handle_body():
    return s3d.group(
        "arch_handle_body",
        s3d.transform(arch_handle("arch_handle"), x=0, y=0, z=12.37, rx=0, ry=0, rz=0),
    )


def arch_handle(name, width=50, depth=20, height=24.74):
    outer = width / 2
    inner = outer - (width - 45) / 2
    center = -height / 2
    outer_profile = s3d.poly(
        [s3d.arc(center=(0, center), r=outer, start=0, end=180), (-outer, center), (outer, center)]
    )
    inner_profile = s3d.poly(
        [s3d.arc(center=(0, center), r=inner, start=0, end=180), (-inner, center), (inner, center)]
    )
    shell = s3d.extrude(name, outer_profile, depth, both=True)
    cutter = s3d.extrude("opening", inner_profile, depth + 2, both=True)
    shell = s3d.cut(shell, cutter)
    return s3d.at(shell, rx=90)
