import math

import sand3d as s3d


def press_platen_alone():
    b0 = press_platen_body()
    return s3d.assembly("press_platen_alone", b0)


def press_platen_body():
    return s3d.group(
        "press_platen_body",
        s3d.transform(press_platen("press_platen"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def press_platen(name, w=508, d=508, t=25.4, bore_d=114.76, pattern_r=179.61):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.ring(4, pattern_r, start=45))
    return plate
