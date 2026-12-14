import math

import sand3d as s3d


def triangular_cam_alone():
    b0 = triangular_cam_body()
    return s3d.assembly("triangular_cam_alone", b0)


def triangular_cam_body():
    return s3d.group(
        "triangular_cam_body",
        s3d.transform(triangular_cam("triangular_cam"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def triangular_cam(name, width=60.52, depth=51.47, height=50.8, centre_x=1.1, centre_y=-7.76):
    outline = s3d.poly(
        [(-width / 2, 3 * centre_y), (width / 2, -depth / 2), (3 * centre_x, depth / 2)]
    )
    return s3d.extrude(name, outline, height, both=True)
