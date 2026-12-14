import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def mounting_base(
    name, w=80, d=40, t=10, bore=8, small=3, saddle_d=100, slope=15, hole_x=35, hole_y=10
):
    rise = w / 2 * math.tan(math.radians(slope))
    outline = s3d.poly([(-w / 2, -t / 2), (w / 2, -t / 2), (w / 2, 0), (0, rise), (-w / 2, 0)])
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    plate = saddle_cut(plate, saddle_d, d)
    plate = mounting_holes(plate, small, bore, t, hole_x, hole_y)
    return plate


def saddle_cut(plate, diameter, depth):
    tool = s3d.at(
        s3d.extrude("saddle", s3d.circle(diameter), depth, both=True), rx=90, z=diameter / 2
    )
    return s3d.cut(plate, tool)


def mounting_holes(plate, small, bore, thickness, x, y):
    frames = s3d.grid(2, 2, 2 * x, 2 * y, on=s3d.Frame((0, 0, thickness / 2)))
    return s3d.hole(plate, small, cbore=(bore, thickness / 2), on=frames)
