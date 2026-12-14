import math

import sand3d as s3d


def indexing_wheel_alone():
    b0 = indexing_wheel_body()
    return s3d.assembly("indexing_wheel_alone", b0)


def indexing_wheel_body():
    return s3d.group(
        "indexing_wheel_body",
        s3d.transform(indexing_wheel("indexing_wheel"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def indexing_wheel(name):
    plate = s3d.at(s3d.cylinder("plate", 123, 3.04), z=-6.5)
    s3d.hole(plate, 29.8, depth=2.54, on=s3d.ring(8, 45).move(z=-3.46))
    s3d.hole(plate, 28.8, depth=0.5, on=s3d.ring(8, 45).move(z=-6))
    hub = s3d.at(s3d.cylinder("hub", 18.7, 9.96), z=-3.46)
    s3d.join(plate, hub)
    return plate
