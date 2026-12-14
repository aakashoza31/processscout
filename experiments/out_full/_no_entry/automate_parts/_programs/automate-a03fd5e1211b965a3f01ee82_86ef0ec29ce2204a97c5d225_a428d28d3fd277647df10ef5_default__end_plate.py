import math

import sand3d as s3d


def end_plate_alone():
    b0 = end_plate_body()
    return s3d.assembly("end_plate_alone", b0)


def end_plate_body():
    return s3d.group(
        "end_plate_body",
        s3d.transform(end_plate("end_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def end_plate(
    name,
    d=98,
    t=20,
    bore_d=36,
    recess_d=70,
    lip_d=94.8,
    lip_depth=1,
    hole_d=4,
    pitch=90,
    sink_d=8,
    skin=0.05,
):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    plate = stepped_bore(plate, bore_d, recess_d, lip_d, t, lip_depth)
    plate = mounting_holes(plate, hole_d, pitch, sink_d)
    return s3d.shell(plate, skin, open="top")


def stepped_bore(plate, bore_d, recess_d, lip_d, t, lip_depth):
    s3d.hole(plate, bore_d)
    bottom = s3d.bbox(plate, "-Z")
    s3d.hole(plate, recess_d, depth=t / 2, on=bottom)
    s3d.hole(plate, lip_d, depth=lip_depth, on=bottom)
    return plate


def mounting_holes(plate, hole_d, pitch, sink_d):
    frames = s3d.grid(1, 2, py=pitch, on=s3d.bbox(plate, "+Z"))
    return s3d.hole(plate, hole_d, csk=(sink_d, 90), on=frames)
