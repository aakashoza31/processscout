import math

import sand3d as s3d


def nameplate_alone():
    b0 = nameplate_body()
    return s3d.assembly("nameplate_alone", b0)


def nameplate_body():
    return s3d.group(
        "nameplate_body",
        s3d.transform(nameplate("nameplate"), x=0, y=0, z=5.83, rx=0, ry=0, rz=0),
    )


def nameplate(
    name, w=184.15, d=95.25, t=11.65, bore=6.35, rail=19.05, web=5.08, relief=5.30, raised=1.27
):
    bottom = -t / 2
    top = t / 2 - raised
    floor = bottom + relief
    shoulder = w / 2 - rail
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (-shoulder, bottom),
            (-shoulder + relief, floor),
            (shoulder - relief, floor),
            (shoulder, bottom),
            (w / 2, bottom),
            (w / 2, top),
            (-w / 2, top),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    drill_rails(plate, bore, w - rail, floor, d)
    return plate


def drill_rails(plate, diameter, pitch, height, depth):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, -depth / 2, height), (0, -1, 0)))
    return s3d.hole(plate, diameter, on=frames)
