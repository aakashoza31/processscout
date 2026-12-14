import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def operating_lever(name, w=19.05, length=152.4, thickness=19.05, bore_d=6.35):
    bar = s3d.extrude(name, s3d.rect(w, length), thickness, both=True)
    s3d.hole(bar, bore_d, on=s3d.local(bar, 0, -63.5, 0, ry=90))
    notch = s3d.at(s3d.box("notch", w, 19.05, thickness / 2), y=53.975)
    s3d.cut(bar, notch)
    return bar
