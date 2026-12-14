import math

import sand3d as s3d


def driver_disc_alone():
    b0 = driver_disc_body()
    return s3d.assembly("driver_disc_alone", b0)


def driver_disc_body():
    return s3d.group(
        "driver_disc_body",
        s3d.transform(driver_disc("driver_disc"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def driver_disc(name, d=127.92, t=3.18, bore_d=19.81, offset_x=25.54, offset_y=43.91):
    disc = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(disc, bore_d, on=[(0, 0), (offset_x, offset_y)])
    return disc
