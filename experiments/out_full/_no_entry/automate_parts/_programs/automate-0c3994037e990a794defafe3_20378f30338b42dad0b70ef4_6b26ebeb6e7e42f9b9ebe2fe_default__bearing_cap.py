import math

import sand3d as s3d


def bearing_cap_alone():
    b0 = bearing_cap_body()
    return s3d.assembly("bearing_cap_alone", b0)


def bearing_cap_body():
    return s3d.group(
        "bearing_cap_body",
        s3d.transform(bearing_cap("bearing_cap"), x=0, y=0, z=6.25, rx=0, ry=0, rz=0),
    )


def bearing_cap(name, w=70, d=40, t=12.5, mount_d=4.5, bore_d=15, end_depth=5, arch_d=25):
    cap = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    mounting_holes(cap, w, d, t, mount_d, end_depth)
    bearing_bores(cap, w, d, t, bore_d)
    end_reliefs(cap, w, d, t, end_depth, arch_d)
    return cap


def mounting_holes(cap, w, d, t, diameter, margin):
    s3d.hole(cap, diameter, on=s3d.grid(2, 2, w - 2 * margin, bore_pitch(d)).move(z=t / 2))
    s3d.hole(cap, diameter, on=s3d.grid(1, 2, 0, d - 2 * margin).move(z=t / 2))


def bore_pitch(depth):
    return depth * 15 / 40


def bearing_bores(cap, w, d, t, diameter):
    plane = s3d.Frame((0, d / 2, -t / 2), normal=(0, 1, 0))
    s3d.hole(cap, diameter, on=s3d.grid(2, 1, w / 2, on=plane))


def end_reliefs(cap, w, d, t, depth, diameter):
    tool = s3d.extrude("end relief", s3d.rect(w / 4, depth), t, both=True)
    tool = s3d.at(tool, x=w * 3 / 8, y=(d - depth) / 2)
    plane = s3d.Frame((w / 4, d / 2, -t / 2), normal=(0, 1, 0))
    s3d.hole(tool, diameter, on=plane)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    pair = s3d.join(tool, other)
    opposite = s3d.transform(s3d.copy(pair), mirror="y")
    s3d.cut(cap, pair, opposite)
