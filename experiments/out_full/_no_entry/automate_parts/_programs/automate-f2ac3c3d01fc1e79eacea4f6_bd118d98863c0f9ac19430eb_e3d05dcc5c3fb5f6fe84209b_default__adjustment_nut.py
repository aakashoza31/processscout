import math

import sand3d as s3d


def adjustment_nut_alone():
    b0 = adjustment_nut_body()
    return s3d.assembly("adjustment_nut_alone", b0)


def adjustment_nut_body():
    return s3d.group(
        "adjustment_nut_body",
        s3d.transform(adjustment_nut("adjustment_nut"), x=0, y=0, z=14.89, rx=0, ry=0, rz=0),
    )


def adjustment_nut(
    name, diameter=54.99, height=26.99, bore_d=27.04, major_d=31.75, flats=47.62, pitch=3.175
):
    nut = s3d.at(s3d.extrude(name, s3d.polygon(6, diameter), height, both=True), rz=30)
    nut = end_bevels(nut, diameter, flats, height)
    nut = threaded_bore(nut, bore_d, major_d, height, pitch)
    return s3d.at(nut, z=-0.04)


def end_bevels(nut, diameter, flats, height):
    depth = (diameter - flats) / (2 * math.tan(math.radians(60)))
    top = s3d.at(s3d.cone("bevel", diameter, depth, d2=flats), z=height / 2 - depth)
    bottom = s3d.transform(s3d.copy(top), mirror="z")
    middle = s3d.extrude("envelope", s3d.circle(diameter), height - 2 * depth, both=True)
    return s3d.intersect(nut, s3d.join(middle, top, bottom))


def threaded_bore(nut, minor, major, height, pitch):
    nut = s3d.hole(nut, minor)
    tool = s3d.at(
        s3d.thread("thread_cutter", major - pitch / 8, height + 2 * pitch, pitch),
        z=-height / 2 - pitch,
    )
    nut = s3d.cut(nut, tool)
    nut = s3d.hole(nut, minor, csk=(major, 90), on=s3d.bbox(nut, "+Z"))
    return s3d.hole(nut, minor, csk=(major, 90), on=s3d.bbox(nut, "-Z"))
