import math

import sand3d as s3d


def platform_plate_alone():
    b0 = platform_plate_body()
    return s3d.assembly("platform_plate_alone", b0)


def platform_plate_body():
    return s3d.group(
        "platform_plate_body",
        s3d.transform(platform_plate("platform_plate"), x=0, y=0, z=57.15, rx=0, ry=0, rz=0),
    )


def platform_plate(name, width=304.8, depth=304.8, height=114.3):
    t = height / 9
    top = height / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, depth), t), z=top - t)
    plate = top_openings(plate, width, depth, t)
    web = s3d.at(s3d.extrude("web", s3d.rect(2 * t, 4 * t), height - t), x=-2 * t, z=-top)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(t), 2 * t, both=True), ry=90, z=-top + 2 * t)
    return s3d.join(plate, web, shaft)


def top_openings(plate, width, depth, t):
    s3d.pocket(
        plate,
        s3d.rect(t, depth),
        depth=t / 2,
        on=s3d.grid(2, 1, width / 2 - t, on=plate.face("top")),
    )
    s3d.pocket(plate, s3d.rect(t, depth / 2 + 3 * t), depth=t, on=plate.face("top"))
    return plate
