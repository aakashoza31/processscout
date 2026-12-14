import math

import sand3d as s3d


def cross_clamp_alone():
    b0 = cross_clamp_body()
    return s3d.assembly("cross_clamp_alone", b0)


def cross_clamp_body():
    return s3d.group(
        "cross_clamp_body",
        s3d.transform(cross_clamp("cross_clamp"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def cross_clamp(name, width=25.5, height=35, bore_d=10.2, boss_d=16, bevel=1.3, mouth=0.6):
    shift = (width - boss_d) / 2
    arm = width / 2 + shift
    upright = s3d.at(s3d.extrude(name, s3d.circle(boss_d), height, both=True), x=-shift, y=shift)
    s3d.chamfer(upright, bevel, edges="top bottom")
    branch = radial_boss("x_boss", boss_d, arm, bevel)
    branch = s3d.at(branch, x=-shift, y=shift, ry=90)
    other = radial_boss("y_boss", boss_d, arm, bevel)
    other = s3d.at(other, x=-shift, y=shift, rx=90)
    part = s3d.join(upright, branch, other)
    s3d.hole(part, bore_d, on=s3d.Frame((-shift, shift, height / 2)), csk=(bore_d + 2 * mouth, 90))
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((-shift, shift, -height / 2), normal=(0, 0, -1)),
        depth=mouth,
        csk=(bore_d + 2 * mouth, 90),
    )
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((width / 2, shift, 0), normal=(1, 0, 0)),
        depth=arm,
        csk=(bore_d + 2 * mouth, 90),
    )
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((-shift, -width / 2, 0), normal=(0, -1, 0)),
        depth=arm,
        csk=(bore_d + 2 * mouth, 90),
    )
    return part


def radial_boss(name, diameter, length, bevel):
    boss = s3d.cylinder(name, diameter, length)
    return s3d.chamfer(boss, bevel, edges="top")
