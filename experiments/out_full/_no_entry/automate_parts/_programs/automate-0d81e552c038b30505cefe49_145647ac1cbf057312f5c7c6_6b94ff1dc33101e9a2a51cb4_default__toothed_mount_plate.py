import math

import sand3d as s3d


def toothed_mount_plate_alone():
    b0 = toothed_mount_plate_body()
    return s3d.assembly("toothed_mount_plate_alone", b0)


def toothed_mount_plate_body():
    return s3d.group(
        "toothed_mount_plate_body",
        s3d.transform(toothed_mount_plate("toothed_mount_plate"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def toothed_mount_plate(
    name, w=50, d=34, t=8, corner=5, channel=9.5, bore=5.6, tooth=1.36, pitch=2, teeth=7
):
    floor = t / 4
    plate = s3d.extrude(name, s3d.rect(w, d, r=corner), t, both=True)
    plate = channel_pockets(plate, w, t, floor, corner, channel)
    s3d.hole(plate, bore, on=s3d.grid(2, 2, w - 2 * corner, d - 2 * (corner + 1)))
    rack = toothed_rack("rack", pitch, teeth, tooth, pitch, t - floor)
    rack = s3d.at(rack, z=-t / 2 + floor)
    twin = s3d.transform(s3d.copy(rack), mirror="x")
    return s3d.join(plate, rack, twin)


def channel_pockets(plate, w, t, floor, corner, channel):
    end = -corner
    outer = -w / 2 + corner
    flare = 2 * corner
    profile = s3d.poly(
        [
            (-w, flare),
            (-w / 2, flare),
            s3d.arc(center=(outer, flare), r=corner, start=180, end=270),
            (end, channel / 2),
            s3d.arc(center=(end, 0), r=channel / 2, start=90, end=-90),
            (outer, -corner),
            s3d.arc(center=(outer, -flare), r=corner, start=90, end=180),
            (-w, -flare),
        ]
    )
    cutter = s3d.at(s3d.extrude("channel", profile, t - floor), z=-t / 2 + floor)
    twin = s3d.transform(s3d.copy(cutter), mirror="x")
    return s3d.cut(plate, cutter, twin)


def toothed_rack(name, start, count, tooth, pitch, height):
    center = start + (count - 1) * pitch / 2
    stem = s3d.at(s3d.extrude(name, s3d.slot((count - 1) * pitch + tooth, tooth), height), x=center)
    lobes = s3d.at(
        s3d.cylinder("lobes", tooth, height), on=s3d.grid(count, 2, pitch, tooth).move(x=center)
    )
    return s3d.join(stem, lobes)
