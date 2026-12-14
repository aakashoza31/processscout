import math

import sand3d as s3d


def gear_sector_alone():
    b0 = gear_sector_body()
    return s3d.assembly("gear_sector_alone", b0)


def gear_sector_body():
    return s3d.group(
        "gear_sector_body",
        s3d.transform(gear_sector("gear_sector"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def gear_sector(name, width=61.28, depth=23.67, thickness=3, radius=40, center_y=-28.16):
    outline = s3d.poly(
        [
            s3d.arc(center=(0, center_y), r=radius, start=40, end=140),
            (-23.0, -8.59),
            (-12.8, -6.43),
            (-15.0, -2.11),
            (-4.46, -3.26),
            (-5.18, 1.48),
            (4.46, -3.12),
            (5.18, 1.48),
            (12.51, -6.14),
            (15.10, -2.11),
            (19.27, -11.75),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
