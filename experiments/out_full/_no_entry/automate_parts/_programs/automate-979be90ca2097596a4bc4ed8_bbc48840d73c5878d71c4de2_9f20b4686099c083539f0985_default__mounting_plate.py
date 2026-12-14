import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=8.25, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    w=60,
    d=12.4,
    h=16.5,
    wall=2,
    end_wall=2.2,
    lip=2.5,
    stem=3,
    flange=8,
    floor=1.5,
    catch_pitch=18,
    catch_height=5,
    catch_width=3,
    catch_tip=4.5,
):
    front = d / 2 - 6
    back = -d / 2
    web = s3d.at(s3d.extrude(name, s3d.rect(w, wall), h, both=True), y=front - wall / 2)
    base = s3d.at(
        s3d.box("floor", w, front - back - wall, floor), y=(back + front - wall) / 2, z=-h / 2
    )
    end = s3d.extrude(
        "end rail",
        s3d.poly(
            [
                (-w / 2, back),
                (-w / 2 + end_wall + lip, back),
                (-w / 2 + end_wall + lip, back + wall),
                (-w / 2 + end_wall, back + wall),
                (-w / 2 + end_wall, front - wall),
                (-w / 2, front - wall),
            ]
        ),
        h,
        both=True,
    )
    other = s3d.transform(s3d.copy(end), mirror="x")
    middle = s3d.extrude(
        "middle rail",
        s3d.poly(
            [
                (-flange / 2, back),
                (flange / 2, back),
                (flange / 2, back + wall),
                (stem / 2, back + wall),
                (stem / 2, front - wall),
                (-stem / 2, front - wall),
                (-stem / 2, back + wall),
                (-flange / 2, back + wall),
            ]
        ),
        h,
        both=True,
    )
    s3d.join(web, base, end, other, middle)
    return add_catches(
        web, h, front, d / 2, catch_pitch, catch_height, catch_width, catch_tip, wall
    )


def add_catches(ob, height, front, reach, pitch, depth, width, tip, radius):
    centre = -pitch / 2
    outline = s3d.poly(
        [
            (centre - radius, front),
            (centre - radius + width, front),
            (centre - radius + width, reach - width),
            (-tip, reach - width),
            (-tip, reach),
            (centre, reach),
            s3d.arc(center=(centre, reach - radius), r=radius, start=90, end=180),
        ]
    )
    catch = s3d.at(s3d.extrude("catch", outline, depth), z=-height / 2)
    twin = s3d.transform(s3d.copy(catch), mirror="x")
    return s3d.join(ob, catch, twin)
