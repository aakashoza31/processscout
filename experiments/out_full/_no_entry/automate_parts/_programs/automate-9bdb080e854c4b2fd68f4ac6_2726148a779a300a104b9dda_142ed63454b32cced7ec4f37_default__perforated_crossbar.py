import math

import sand3d as s3d


def perforated_crossbar_alone():
    b0 = perforated_crossbar_body()
    return s3d.assembly("perforated_crossbar_alone", b0)


def perforated_crossbar_body():
    return s3d.group(
        "perforated_crossbar_body",
        s3d.transform(perforated_crossbar("perforated_crossbar"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def perforated_crossbar(
    name, length=198, width=48, thickness=30, hole_d=6.4, boss_d=48, corner_r=9, socket_flats=18.88
):
    plate_t = thickness / 3
    bottom = -thickness / 2
    shoulder = thickness / 2 - plate_t
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, width, r=corner_r), plate_t), z=shoulder)
    boss = s3d.at(s3d.cylinder("boss", boss_d, thickness - plate_t), z=bottom)
    plate = s3d.join(plate, boss)
    plate = add_ribs(plate, length, boss_d, plate_t, bottom, shoulder)
    plate = drilling(plate, length, width, plate_t, hole_d, corner_r, thickness / 2)
    plate = s3d.hole(plate, boss_d / 4, on=(0, 0, thickness / 2))
    plate = s3d.pocket(
        plate,
        s3d.polygon(6, socket_flats / math.cos(math.radians(30))),
        depth=plate_t * 0.8,
        on=plate.face("top"),
    )
    return plate


def add_ribs(ob, length, boss_d, rib_width, bottom, shoulder):
    profile = s3d.poly([(0, bottom), (boss_d / 2, bottom), (length / 2, shoulder), (0, shoulder)])
    rib = s3d.extrude("rib", profile, rib_width, both=True)
    rib = s3d.at(rib, rx=90)
    twin = s3d.transform(s3d.copy(rib), mirror="x")
    return s3d.join(ob, rib, twin)


def drilling(ob, length, width, t, d, r, top):
    pitch = (length - 2 * r) / 6
    left = s3d.Frame((-2 * pitch, 0, top))
    right = s3d.Frame((2 * pitch, 0, top))
    ob = s3d.hole(ob, d, on=s3d.grid(3, 2, pitch, width - 2 * r, on=left), depth=t)
    return s3d.hole(ob, d, on=s3d.grid(3, 2, pitch, width - 2 * r, on=right), depth=t)
