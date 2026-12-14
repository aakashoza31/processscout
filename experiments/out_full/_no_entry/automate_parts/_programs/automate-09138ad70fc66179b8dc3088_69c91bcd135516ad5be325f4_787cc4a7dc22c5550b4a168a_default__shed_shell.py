import math

import sand3d as s3d


def shed_shell_alone():
    b0 = shed_shell_body()
    return s3d.assembly("shed_shell_alone", b0)


def shed_shell_body():
    return s3d.group(
        "shed_shell_body",
        s3d.transform(shed_shell("shed_shell"), x=0, y=0, z=1500, rx=0, ry=0, rz=0),
    )


def shed_shell(name, length=12000, width=5000, height=3000, wall=200):
    half_l = length / 2
    half_w = width / 2
    shell = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    inner = s3d.extrude(
        "inside", s3d.rect(length - 2 * wall, width - 2 * wall), height + 2, both=True
    )
    shell = s3d.cut(shell, inner)
    window = s3d.box("window", 900, wall + 2, 1400)
    long_frames = s3d.grid(7, 1, 1400).move(y=-half_w + wall / 2)
    windows = s3d.at(window, on=long_frames)
    shell = s3d.cut(shell, *windows)
    end_window = s3d.box("end_window", wall + 2, 700, 1000)
    end_frames = s3d.grid(1, 2, 0, 1100).move(x=half_l - wall / 2)
    ends = s3d.at(end_window, on=end_frames)
    shell = s3d.cut(shell, *ends)
    return shell
