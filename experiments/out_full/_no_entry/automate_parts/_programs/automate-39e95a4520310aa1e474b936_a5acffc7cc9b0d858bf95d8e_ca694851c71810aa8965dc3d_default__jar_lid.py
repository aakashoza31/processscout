import math

import sand3d as s3d


def jar_lid_alone():
    b0 = jar_lid_body()
    return s3d.assembly("jar_lid_alone", b0)


def jar_lid_body():
    return s3d.group(
        "jar_lid_body",
        s3d.transform(jar_lid("jar_lid"), x=0, y=0, z=2.75, rx=0, ry=0, rz=0),
    )


def jar_lid(name, d=62, h=5.5, t=0.7, inner_r=19.23, bottom_r=21.12, trough_r=24.515, rim_r=27.41):
    return s3d.revolve(name, lid_section(d / 2, h / 2, t, inner_r, bottom_r, trough_r, rim_r))


def lid_section(radius, half_h, t, crest, inner, trough, rim):
    floor = -half_h + t
    center = t / 2 - 0.1
    return s3d.poly(
        [
            (0, center),
            (17.545, center),
            s3d.arc(center=(17.545, center + 0.5), r=0.5, start=-90, end=-5),
            (18.03, 0.85),
            s3d.arc(center=(crest, 0.25), r=1.2, start=150, end=5),
            (inner - 0.5, -1.55),
            s3d.arc(center=(inner, -1.55), r=0.5, start=185, end=270),
            (trough, floor),
            s3d.arc(center=(trough, -0.55), r=1.5, start=270, end=355),
            (rim - 0.5, 2.25),
            s3d.arc(center=(rim, 2.25), r=0.5, start=175, end=90),
            (radius, half_h),
            (radius, half_h - t),
            (27.225, half_h - t),
            s3d.arc(center=(27.225, 1.05), r=1, start=90, end=175),
            (26.687, -0.924),
            s3d.arc(center=(24.695, -0.75), r=2, start=355, end=270),
            (20.94, -half_h),
            s3d.arc(center=(20.94, -1.75), r=1, start=270, end=185),
            (crest + 0.5, 0.25),
            s3d.arc(center=(crest, 0.25), r=0.5, start=5, end=150),
            (18.59, 0.05),
            s3d.arc(center=(17.725, 0.55), r=1, start=-30, end=-90),
            (0, center - t),
        ]
    )
