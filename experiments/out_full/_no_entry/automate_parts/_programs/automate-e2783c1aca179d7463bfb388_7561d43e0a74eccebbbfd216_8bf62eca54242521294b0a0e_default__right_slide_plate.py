import math

import sand3d as s3d


def right_slide_plate_alone():
    b0 = right_slide_plate_body()
    return s3d.assembly("right_slide_plate_alone", b0)


def right_slide_plate_body():
    return s3d.group(
        "right_slide_plate_body",
        s3d.transform(right_slide_plate("right_slide_plate"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def right_slide_plate(
    name, w=101.6, d=101.6, t=9.53, small=6.35, large=9.53, center=25.4, offset=38.1, diag=26.94
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(
        plate,
        small,
        on=[(-offset, -offset), (-offset, offset), (offset, -offset), (offset, offset)],
    )
    s3d.hole(plate, large, on=[(-diag, -diag), (-diag, diag), (diag, -diag), (diag, diag)])
    s3d.hole(plate, center, on=(0, 0))
    return plate
