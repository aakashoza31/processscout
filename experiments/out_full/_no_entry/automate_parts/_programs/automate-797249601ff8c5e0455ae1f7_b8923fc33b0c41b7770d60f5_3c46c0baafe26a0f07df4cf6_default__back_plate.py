import math

import sand3d as s3d


def back_plate_alone():
    b0 = back_plate_body()
    return s3d.assembly("back_plate_alone", b0)


def back_plate_body():
    return s3d.group(
        "back_plate_body",
        s3d.transform(back_plate("back_plate"), x=0, y=0, z=120, rx=0, ry=0, rz=0),
    )


def back_plate(name, w=120, d=20, h=240):
    t = d / 4
    web = s3d.at(s3d.extrude("web", s3d.rect(w, t), h, both=True), y=-d / 2 + t / 2)
    rail_profile = s3d.poly(
        [(-w / 2, -d / 2), (-w / 2 + t, -d / 2), (-w / 2 + t, d / 2 - t), (-w / 2, d / 2 - t)]
    )
    rail = s3d.extrude("rail", rail_profile, h, both=True)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    s3d.join(web, rail, twin)
    s3d.hole(web, 10, on=s3d.Frame(normal=(0, 1, 0)))
    return s3d.transform(web, mirror="y")
