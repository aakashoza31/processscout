import math

import sand3d as s3d


def slide_housing_alone():
    b0 = slide_housing_body()
    return s3d.assembly("slide_housing_alone", b0)


def slide_housing_body():
    return s3d.group(
        "slide_housing_body",
        s3d.transform(slide_housing("slide_housing"), x=0, y=0, z=47.62, rx=0, ry=0, rz=0),
    )


def slide_housing(
    name, length=349.25, width=76.2, height=95.25, wall=4.7625, lip=3.175, groove=1.5875
):
    w = width / 2
    h = height / 2
    a = -w + lip
    b = a + wall
    profile = s3d.poly(
        [
            (h, -w),
            (h, w),
            (-h, w),
            (-h, -w),
            (-h + wall, -w),
            (-h + wall, a),
            (-h + wall - groove, a),
            (-h + wall - groove, b),
            (-h + wall, b),
            (-h + wall, w - wall),
            (h - wall, w - wall),
            (h - wall, b),
            (h - wall + groove, b),
            (h - wall + groove, a),
            (h - wall, a),
            (h - wall, -w),
        ]
    )
    channel = s3d.at(s3d.extrude(name, profile, length, both=True), ry=90)
    channel = end_walls(channel, length, width, height, wall, lip)
    return channel


def end_walls(ob, length, width, height, wall, lip):
    front = -width / 2 + lip + wall
    depth = width / 2 - front
    end = s3d.at(
        s3d.extrude("end", s3d.rect(wall, depth), height, both=True),
        x=length / 2 - wall / 2,
        y=(front + width / 2) / 2,
    )
    other = s3d.transform(s3d.copy(end), mirror="x")
    ob = s3d.join(ob, end, other)
    extension = s3d.poly(
        [
            (-length / 2, -width / 2),
            (-length / 2 + wall, -width / 2),
            (-length / 2 + wall, -width / 2 + lip),
            (-length / 2 + wall - lip, -width / 2 + lip),
            (-length / 2 + wall - lip, front),
            (-length / 2, front),
        ]
    )
    return s3d.join(ob, s3d.extrude("end_lip", extension, height, both=True))
