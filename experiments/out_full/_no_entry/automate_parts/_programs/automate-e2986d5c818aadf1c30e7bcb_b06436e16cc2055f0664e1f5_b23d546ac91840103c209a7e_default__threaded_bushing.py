import math

import sand3d as s3d


def threaded_bushing_alone():
    b0 = threaded_bushing_body()
    return s3d.assembly("threaded_bushing_alone", b0)


def threaded_bushing_body():
    return s3d.group(
        "threaded_bushing_body",
        s3d.transform(threaded_bushing("threaded_bushing"), x=0, y=0, z=4.17, rx=0, ry=0, rz=0),
    )


def threaded_bushing(
    name,
    outer_d=7.7,
    length=6.7,
    bore_d=3.96,
    thread_d=5,
    thread_pitch=0.8,
    lip_d=8.33,
    lip_t=0.25,
    band_d=8.03,
    relief=1,
    relief_center=0.55,
    end_land=0.65,
    teeth=40,
    skew=20,
):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    lip = s3d.at(s3d.extrude("lip", s3d.circle(lip_d), lip_t), z=length / 2 - lip_t)
    s3d.join(body, lip)
    first_start = -length / 2 + end_land
    first_end = relief_center - relief / 2
    second_start = relief_center + relief / 2
    second_end = length / 2 - lip_t
    serrated_band(body, outer_d, band_d, first_end - first_start, first_start, teeth, skew)
    serrated_band(
        body,
        outer_d,
        band_d,
        second_end - second_start,
        second_start,
        teeth,
        skew * (second_end - second_start) / (first_end - first_start),
    )
    internal_thread(body, bore_d, thread_d, length, thread_pitch)
    return s3d.at(body, rx=-90)


def serrated_band(body, root_d, diameter, length, start, teeth, skew):
    band = s3d.extrude("serrated band", s3d.circle(diameter), length)
    depth = (diameter - root_d) / 2
    radius = diameter / 2
    profile = s3d.poly([(root_d / 2, 0), (radius + depth, -2 * depth), (radius + depth, 2 * depth)])
    cutter = s3d.extrude("flute", profile, length, twist=skew)
    s3d.cut(band, s3d.at(cutter, on=s3d.ring(teeth, 0)))
    s3d.join(body, s3d.at(band, z=start))


def internal_thread(body, minor_d, major_d, length, pitch):
    s3d.hole(body, minor_d)
    tool = s3d.at(
        s3d.thread("thread cutter", major_d, length + 2 * pitch, pitch),
        z=-length / 2 - pitch - (major_d - minor_d) / 6,
    )
    s3d.cut(body, tool)
    s3d.hole(body, minor_d, on=s3d.bbox(body, "+Z"), csk=(major_d + (major_d - minor_d) / 6, 90))
    s3d.hole(body, minor_d, on=s3d.bbox(body, "-Z"), csk=(major_d + (major_d - minor_d) / 6, 90))
