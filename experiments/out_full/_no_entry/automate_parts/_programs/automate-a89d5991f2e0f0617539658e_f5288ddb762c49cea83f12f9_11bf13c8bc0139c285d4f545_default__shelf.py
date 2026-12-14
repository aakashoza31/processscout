import math

import sand3d as s3d


def shelf_alone():
    b0 = shelf_body()
    return s3d.assembly("shelf_alone", b0)


def shelf_body():
    return s3d.group(
        "shelf_body",
        s3d.transform(shelf("shelf"), x=0, y=0, z=7.51, rx=0, ry=0, rz=0),
    )


def shelf(
    name,
    radius=125,
    height=15,
    center=65.39,
    skin=2.5,
    wall=3,
    ring_d=149.62,
    big_hole=30,
    small_hole=20,
    big_pitch=74.614,
    small_pitch=37.477,
    hole_mid=32.14,
    tab_d=6,
    tab_length=20,
    tab_pitch=60,
):
    plate = quarter(name, radius, height, center, bore=small_hole)
    cavity = quarter("recess", radius - skin, height - skin, center)
    cavity = s3d.transform(cavity, z=-skin / 2)
    clip = s3d.at(
        s3d.extrude("recess limits", s3d.rect(2 * radius, 2 * radius), height * 2, both=True),
        x=center - wall - radius,
        y=center - wall - radius,
    )
    cavity = s3d.intersect(cavity, clip)
    rr = ring_d / 2
    rib = s3d.at(
        s3d.revolve(
            "circular web",
            s3d.poly([(rr - wall, -height), (rr, -height), (rr, height), (rr - wall, height)]),
        ),
        x=center,
        y=center,
    )
    diagonal = s3d.at(
        s3d.extrude("diagonal web", s3d.rect(2 * radius, wall), height * 2, both=True),
        x=center - radius / 2,
        y=center - radius / 2,
        rz=45,
    )
    cavity = s3d.cut(cavity, rib)
    cavity = s3d.cut(cavity, diagonal)
    plate = s3d.cut(plate, cavity)
    plate = apertures(plate, big_hole, big_pitch, 0.2, small_hole, small_pitch, hole_mid)
    return add_barrels(plate, center, wall, height, tab_d, tab_length, tab_pitch)


def add_barrels(ob, c, w, h, d, length, pitch):
    barrel = s3d.extrude("edge barrels", s3d.circle(d), length, both=True)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame(origin=(c + w / 2, c - pitch, h / 2 - d / 2)))
    barrels = s3d.at(barrel, on=frames, rx=90)
    side = s3d.join(barrels[0], barrels[1])
    twin = s3d.transform(s3d.copy(side), rz=-90, mirror="x")
    return s3d.join(ob, side, twin)


def quarter(name, r, h, c, bore=0):
    outline = [(c - r, c), s3d.arc(center=(c, c), r=r, start=180, end=270)]
    if bore:
        outline += [(c, c - bore / 2), s3d.arc(center=(c, c), r=bore / 2, start=270, end=180)]
    else:
        outline += [(c, c)]
    return s3d.extrude(name, s3d.poly(outline), h, both=True)


def apertures(ob, big, pitch, mid, small, small_pitch, small_mid):
    frame = s3d.Frame(origin=(mid, mid, 0)).turn(rz=-45)
    s3d.hole(ob, big, on=s3d.grid(2, 1, pitch, on=frame))
    frame = s3d.Frame(origin=(small_mid, small_mid, 0)).turn(rz=-45)
    return s3d.hole(ob, small, on=s3d.grid(2, 1, small_pitch, on=frame))
