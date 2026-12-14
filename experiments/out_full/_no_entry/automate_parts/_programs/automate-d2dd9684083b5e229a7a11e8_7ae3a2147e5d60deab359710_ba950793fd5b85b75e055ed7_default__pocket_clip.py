import math

import sand3d as s3d


def pocket_clip_alone():
    b0 = pocket_clip_body()
    return s3d.assembly("pocket_clip_alone", b0)


def pocket_clip_body():
    return s3d.group(
        "pocket_clip_body",
        s3d.transform(pocket_clip("pocket_clip"), x=0, y=0, z=22.27, rx=0, ry=0, rz=0),
    )


def pocket_clip(name, length=42.92, width=4.112, gauge=1.6, bend=7.017):
    h = length / 2
    return s3d.loft(
        name,
        clip_section(-h, gauge * 0.1, width * 0.85, bend * 0.48),
        clip_section(-h * 0.91, gauge, width * 0.95, bend * 0.36),
        clip_section(-h * 0.85, gauge, width, bend * 0.05),
        clip_section(-h * 0.65, gauge, width, -bend * 0.31),
        clip_section(-h * 0.45, gauge, width, -bend * 0.39),
        clip_section(-h * 0.20, gauge, width, -bend * 0.33),
        clip_section(0, gauge, width, -bend * 0.21),
        clip_section(h * 0.40, gauge, width, bend * 0.06),
        clip_section(h * 0.70, gauge, width, bend * 0.22),
        clip_section(h * 0.90, gauge, width, bend * 0.20),
        clip_section(h * 0.96, gauge * 0.60, width * 0.85, bend * 0.17),
        clip_section(h, gauge * 0.1, width * 0.1, bend * 0.16),
    )


def clip_section(z, gauge, width, x):
    return s3d.station(z, gauge, width, x=x, n=1.5)
