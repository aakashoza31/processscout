import math

import sand3d as s3d


def end_plate_alone():
    b0 = end_plate_body()
    return s3d.assembly("end_plate_alone", b0)


def end_plate_body():
    return s3d.group(
        "end_plate_body",
        s3d.transform(end_plate("end_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def end_plate(name, w=127, t=1.587, h=101.6, hole_d=3.175, corner_r=2.54):
    half = w / 2
    bottom = -h / 2
    shoulder = h / 2 - w * 0.275
    crest = w * 0.15
    outline = s3d.poly(
        [
            (-half + corner_r, bottom),
            (half - corner_r, bottom),
            s3d.arc(center=(half - corner_r, bottom + corner_r), r=corner_r, start=270, end=360),
            (half, shoulder),
            (crest, h / 2),
            (-crest, h / 2),
            (-half, shoulder),
            (-half, bottom + corner_r),
            s3d.arc(center=(-half + corner_r, bottom + corner_r), r=corner_r, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    return mounting_holes(plate, w, h, hole_d)


def mounting_holes(plate, w, h, diameter):
    frame = s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1))
    side_rows = s3d.grid(2, 2, w * 0.9, h * 0.281, on=frame.move(z=-h * 0.109))
    plate = s3d.hole(plate, diameter, on=side_rows)
    bottom_row = s3d.grid(2, 1, w * 0.6, on=frame.move(z=-h / 2 + w * 0.05))
    return s3d.hole(plate, diameter, on=bottom_row)
