import math

import sand3d as s3d


def pivot_link_alone():
    b0 = pivot_link_body()
    return s3d.assembly("pivot_link_alone", b0)


def pivot_link_body():
    return s3d.group(
        "pivot_link_body",
        s3d.transform(pivot_link("pivot_link"), x=0, y=0, z=762, rx=0, ry=0, rz=0),
    )


def pivot_link(name, w=3048, d=1524, h=1524, ear_t=254, pivot_d=381, hole_d=254, counter_d=406.4):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d / 2), h, both=True), y=d / 4)
    plate = mounting_bores(plate, w * 3 / 4, h / 2, hole_d, counter_d, ear_t)
    ear = pivot_ear(ear_t, d / 4, pivot_d)
    ear = s3d.at(ear, x=ear_t)
    other = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(plate, ear, other)


def mounting_bores(ob, pitch_x, pitch_z, diameter, counter_d, counter_depth):
    face = s3d.Frame((0, 0, 0), normal=(0, -1, 0))
    frames = s3d.grid(2, 2, pitch_x, pitch_z, on=face)
    return s3d.hole(ob, diameter, on=frames, cbore=(counter_d, counter_depth))


def pivot_ear(t, radius, bore):
    stem = s3d.at(s3d.extrude("ear", s3d.rect(t, radius), radius * 2, both=True), y=-radius / 2)
    end = s3d.at(s3d.extrude("round_end", s3d.circle(radius * 2), t, both=True), ry=90, y=-radius)
    stem = s3d.join(stem, end)
    return s3d.hole(stem, bore, on=s3d.Frame((-t / 2, -radius, 0), normal=(-1, 0, 0)))
