import math

import sand3d as s3d


def left_slide_plate_alone():
    b0 = left_slide_plate_body()
    return s3d.assembly("left_slide_plate_alone", b0)


def left_slide_plate_body():
    return s3d.group(
        "left_slide_plate_body",
        s3d.transform(left_slide_plate("left_slide_plate"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def left_slide_plate(name, w=101.6, d=101.6, t=9.53):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    # Shallow reliefs inset from the four edges, leaving a thinner central field.
    s3d.pocket(plate, s3d.rect(w - 12.7, d - 12.7), depth=3.18, on=plate.face("top"))
    s3d.hole(plate, 25.4, depth=t, on=(0, 0))
    s3d.hole(
        plate,
        6.35,
        depth=6.35,
        on=[(-38.1, 38.1, -1.59), (38.1, -38.1, -1.59), (38.1, 38.1, -1.59), (-38.1, -38.1, -1.59)],
    )
    s3d.hole(
        plate,
        9.53,
        depth=6.35,
        on=[
            (-26.94, 26.94, -1.59),
            (26.94, 26.94, -1.59),
            (26.94, -26.94, -1.59),
            (-26.94, -26.94, -1.59),
        ],
    )
    return plate
