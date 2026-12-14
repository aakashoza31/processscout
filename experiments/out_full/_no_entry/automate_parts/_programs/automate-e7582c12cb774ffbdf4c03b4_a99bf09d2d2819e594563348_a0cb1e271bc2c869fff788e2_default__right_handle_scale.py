import math

import sand3d as s3d


def right_handle_scale_alone():
    b0 = right_handle_scale_body()
    return s3d.assembly("right_handle_scale_alone", b0)


def right_handle_scale_body():
    return s3d.group(
        "right_handle_scale_body",
        s3d.transform(
            right_handle_scale("right_handle_scale"), x=0, y=0, z=20.85, rx=0, ry=0, rz=0
        ),
    )


def right_handle_scale(name, w=104.7, t=7, h=40):
    plate = s3d.extrude(name, s3d.rect(w, h, r=16), t, both=True)
    plate = s3d.at(plate, rx=90, x=0.3679, y=-1.39, z=0.39)
    face = s3d.bbox(plate, "-Y")
    s3d.hole(plate, 5, on=face.move(x=23, y=0.39))
    s3d.hole(plate, 5, on=face.move(x=-27, y=0.39))
    s3d.pocket(plate, s3d.slot(13.1, 3), depth=t, on=face.move(x=-44.5, y=12.9).turn(rz=45))
    return plate
