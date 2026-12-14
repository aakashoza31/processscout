import math

import sand3d as s3d


def shelves_alone():
    b0 = shelves_body()
    return s3d.assembly("shelves_alone", b0)


def shelves_body():
    return s3d.group(
        "shelves_body",
        s3d.transform(shelves("shelves"), x=0, y=0, z=245, rx=0, ry=0, rz=0),
    )


def shelves(name, width=478, thickness=18, height=490, bore_d=8, bore_z=205):
    panel = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    return shelf_bore(panel, bore_d, bore_z)


def shelf_bore(panel, d, z):
    return s3d.hole(panel, d, on=s3d.local(panel, z=z, ry=90))
