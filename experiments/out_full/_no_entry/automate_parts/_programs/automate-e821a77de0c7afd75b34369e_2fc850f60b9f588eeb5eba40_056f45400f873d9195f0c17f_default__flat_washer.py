import math

import sand3d as s3d


def flat_washer_alone():
    b0 = flat_washer_body()
    return s3d.assembly("flat_washer_alone", b0)


def flat_washer_body():
    return s3d.group(
        "flat_washer_body",
        s3d.transform(flat_washer("flat_washer"), x=0, y=0, z=8.34, rx=0, ry=0, rz=0),
    )


def flat_washer(name, outer_d=15.4, thickness=3.2, bore_d=5.3):
    plate_t = thickness * 0.7 / 3.2
    rim_t = thickness - plate_t
    plate = s3d.extrude(name, s3d.circle(outer_d), plate_t, both=True)
    s3d.hole(plate, bore_d)
    plate = s3d.at(plate, rx=90, y=-1.25)
    rim = s3d.extrude("rim", s3d.circle(outer_d), rim_t, both=True)
    s3d.hole(rim, 14)
    rim = s3d.at(rim, rx=90, y=0.35)
    s3d.join(plate, rim)
    return plate
