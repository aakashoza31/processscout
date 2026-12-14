import math

import sand3d as s3d


def yoyo_shell_alone():
    b0 = yoyo_shell_body()
    return s3d.assembly("yoyo_shell_alone", b0)


def yoyo_shell_body():
    return s3d.group(
        "yoyo_shell_body",
        s3d.transform(yoyo_shell("yoyo_shell"), x=0, y=0, z=31.45, rx=0, ry=0, rz=0),
    )


def yoyo_shell(name, length=21.1, diameter=58.11, wall=2, lip=1.2, bore=4):
    h = length / 2
    r = diameter / 2
    outline = [
        (r - lip / 2, -h),
        (r, -h + lip / 2),
        (r, -h + lip),
        (26.4, -h + lip),
        (26.4, -3.35),
        (22.16, -0.5),
        (17.425, 2.5),
        (14.51, 4.4),
        (12.97, 5.93),
        (11.73, 7.7),
        (10.695, 9.4),
        (9.55, 9.55),
        (9.55, 8.4),
        (6.9, 8.4),
        (6.9, 9.6),
        (6.45, 9.6),
        (6.45, 9),
        (bore, 9),
        (bore, 9.55),
        (3.2, 9.55),
        (3.2, h),
        (bore / 2, h),
        (bore / 2, 7.75),
        (0, 6.4),
        (0, 5.9),
        (3.2, 7.2),
        (5.775, 7.2),
        (5.775, 7.7),
        (8.5, 7.2),
        (8.5, 4.45),
        (10.27, 4.45),
        (12.47, 3.94),
        (15.155, 2.53),
        (19.22, -0.2),
        (22.095, -2.05),
        (24.4, -3.75),
        (24.4, -8.55),
        (23.9, -9.05),
        (23.9, -9.55),
        (24.9, -h),
    ]
    shell = s3d.revolve(name, s3d.poly(outline))
    return s3d.at(shell, ry=90)
