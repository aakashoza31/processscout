import math

import sand3d as s3d


def pendulum_rod_alone():
    b0 = pendulum_rod_body()
    return s3d.assembly("pendulum_rod_alone", b0)


def pendulum_rod_body():
    return s3d.group(
        "pendulum_rod_body",
        s3d.transform(pendulum_rod("pendulum_rod"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def pendulum_rod(name, w=5, d=10, length=120, bore_d=5):
    rod = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    s3d.hole(rod, bore_d, on=s3d.local(rod, 0, 0, 54.99, 0, 90, 0), depth=w)
    return rod
