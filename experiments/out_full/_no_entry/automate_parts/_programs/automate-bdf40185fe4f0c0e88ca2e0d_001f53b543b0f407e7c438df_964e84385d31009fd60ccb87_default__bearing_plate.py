import math

import sand3d as s3d


def bearing_plate_alone():
    b0 = bearing_plate_body()
    return s3d.assembly("bearing_plate_alone", b0)


def bearing_plate_body():
    return s3d.group(
        "bearing_plate_body",
        s3d.transform(bearing_plate("bearing_plate"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def bearing_plate(
    name,
    w=44.45,
    depth=25.4,
    h=44.45,
    plate_t=9.53,
    boss_d=10.79,
    bore_d=9.53,
    pitch=31.76,
    pilot_d=7.94,
    pilot_depth=6.35,
    pilot_z=-3.17,
):
    back = depth / 2 - plate_t
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, h), plate_t, both=True), rx=90, y=(depth - plate_t) / 2
    )
    plate = rear_bosses(plate, boss_d, depth - plate_t, pitch, back)
    plate = s3d.hole(
        plate, bore_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, depth / 2, -pitch / 2), (0, 1, 0)))
    )
    plate = pilot_drill(plate, pilot_d, pilot_depth, pilot_z, depth / 2)
    return plate


def rear_bosses(plate, d, length, pitch, back):
    boss = s3d.cylinder("boss", d, length)
    bosses = s3d.at(boss, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, back, -pitch / 2), (0, -1, 0))))
    return s3d.join(plate, bosses)


def pilot_drill(plate, d, depth, z, front):
    frame = s3d.Frame((0, front, z), (0, 1, 0))
    plate = s3d.hole(plate, d, depth=depth, on=frame)
    tip_h = d / 2 / math.tan(math.radians(118 / 2))
    tip = s3d.at(s3d.cone("drill_point", d, tip_h), on=s3d.Frame((0, front - depth, z), (0, -1, 0)))
    return s3d.cut(plate, tip)
