import math

import sand3d as s3d


def carriage_track_plate_alone():
    b0 = carriage_track_plate_body()
    return s3d.assembly("carriage_track_plate_alone", b0)


def carriage_track_plate_body():
    return s3d.group(
        "carriage_track_plate_body",
        s3d.transform(
            carriage_track_plate("carriage_track_plate"), x=0, y=0, z=20, rx=0, ry=0, rz=0
        ),
    )


def carriage_track_plate(
    name,
    w=153,
    d=152,
    h=40,
    plate_t=16,
    rim_h=5,
    rim_w=13,
    rail_w=20,
    groove_w=6,
    groove_h=10,
    track_w=4,
):
    floor = -1
    top = floor + plate_t
    ob = s3d.at(s3d.extrude(name, s3d.rect(w, d), plate_t, both=True), z=(floor + top) / 2)
    rim = s3d.at(s3d.extrude("rim", s3d.rect(w, d), rim_h), z=top)
    opening = s3d.loft(
        "recess",
        s3d.station(top, w - 2 * rim_w, d - 2 * (rim_w + 2), n=40),
        s3d.station(h / 2, w - 2 * rim_w + 4, d - 2 * rim_w, n=40),
        s3d.station(h, w - 2 * rim_w + 4, d - 2 * rim_w, n=40),
    )
    s3d.cut(rim, opening)
    end = s3d.at(
        s3d.extrude("end_step", s3d.rect(groove_w, d), rim_h), x=w / 2 - groove_w / 2, z=top
    )
    s3d.cut(rim, end)
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_w, d), h / 2 + floor), x=w / 2 - rail_w / 2, z=-h / 2
    )
    groove = s3d.at(
        s3d.extrude("rail_groove", s3d.rect(groove_w, d), groove_h),
        x=w / 2 - groove_w / 2,
        z=-h / 2 + (h / 2 + floor - groove_h) / 2,
    )
    s3d.cut(rail, groove)
    s3d.join(ob, rim, rail)
    add_track(ob, plate_t, track_w, floor)
    return ob


def add_track(ob, thickness, width, z):
    path = s3d.spline(
        [
            (-4, -45),
            (-36, -38),
            (-46, -30),
            (-36, -22),
            (28, -9),
            (40, 0),
            (28, 9),
            (-36, 22),
            (-46, 30),
            (-36, 38),
            (-4, 45),
        ],
        tangents=((-1, 0), (1, 0)),
    )
    tool = s3d.at(s3d.extrude("track", s3d.stroke(path, width), thickness + 2), z=z - 1)
    s3d.cut(ob, tool)
