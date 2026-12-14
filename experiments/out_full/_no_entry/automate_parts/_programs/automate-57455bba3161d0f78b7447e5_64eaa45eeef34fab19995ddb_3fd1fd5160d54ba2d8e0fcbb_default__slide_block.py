import math

import sand3d as s3d


def slide_block_alone():
    b0 = slide_block_body()
    return s3d.assembly("slide_block_alone", b0)


def slide_block_body():
    return s3d.group(
        "slide_block_body",
        s3d.transform(slide_block("slide_block"), x=0, y=0, z=8.75, rx=0, ry=0, rz=0),
    )


def slide_block(
    name, w=30, d=26, h=17.5, corner=1.4, pilot=5, counter=9, bore_length=10, cross=2, bore_z=0.06
):
    body = rounded_block(name, w, d, h, corner)
    body = stepped_bore(body, pilot, counter, bore_length, d / 2, bore_z)
    body = cross_holes(body, w, cross, bore_length, bore_z)
    return body


def rounded_block(name, w, d, h, r):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)


def stepped_bore(ob, pilot, counter, length, end, z):
    frame = s3d.Frame((0, end, z), normal=(0, 1, 0))
    return s3d.hole(ob, pilot, depth=2 * length, cbore=(counter, length), on=frame)


def cross_holes(ob, width, diameter, length, z):
    right = s3d.Frame((width / 2, 0, z), normal=(1, 0, 0))
    left = s3d.Frame((-width / 2, diameter, z), normal=(-1, 0, 0))
    ob = s3d.hole(ob, diameter, depth=length, on=s3d.grid(2, 1, 3 * diameter, on=right))
    return s3d.hole(ob, diameter, depth=length, on=s3d.grid(2, 1, 5 * diameter, on=left))
