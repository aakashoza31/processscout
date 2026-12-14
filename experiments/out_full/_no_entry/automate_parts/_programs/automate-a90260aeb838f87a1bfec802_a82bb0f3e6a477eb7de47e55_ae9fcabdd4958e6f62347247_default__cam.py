import math

import sand3d as s3d


def cam_alone():
    b0 = cam_body()
    return s3d.assembly("cam_alone", b0)


def cam_body():
    return s3d.group(
        "cam_body",
        s3d.transform(cam("cam"), x=0, y=0, z=53.09, rx=0, ry=0, rz=0),
    )


def cam(name, width=99.38, thickness=30.48, height=106.19, bore_d=17.65):
    # Seven measured silhouette corners; x and height offsets are scaled from the box.
    outline = s3d.poly(
        [
            (-width * 0.206, height / 2),
            (width * 0.34, height * 0.30),
            (width / 2, height * 0.045),
            (width * 0.465, -height * 0.385),
            (-width * 0.14, -height / 2),
            (-width / 2, -height * 0.23),
            (-width * 0.42, height * 0.13),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, bore_d, on=(-18.27, 23.56))
    return s3d.at(plate, rx=90)
