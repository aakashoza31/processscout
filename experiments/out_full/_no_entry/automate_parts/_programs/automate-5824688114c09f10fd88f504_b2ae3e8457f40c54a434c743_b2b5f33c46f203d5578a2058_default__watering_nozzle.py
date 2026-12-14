import math

import sand3d as s3d


def watering_nozzle_alone():
    b0 = watering_nozzle_body()
    return s3d.assembly("watering_nozzle_alone", b0)


def watering_nozzle_body():
    return s3d.group(
        "watering_nozzle_body",
        s3d.transform(watering_nozzle("watering_nozzle"), x=0, y=0, z=7.68, rx=0, ry=0, rz=0),
    )


def watering_nozzle(name, d=70, h=15, rim=1.5, outlet=3.5, pitch=12.5, chamber=45, jet=2):
    plate = s3d.at(s3d.cylinder(name, d, h), z=-h / 2)
    s3d.chamfer(plate, rim, edges="top", angle=30.96)
    nozzle_holes(plate, outlet, pitch, h)
    bottom_chamber(plate, chamber, pitch, outlet, h)
    spray_holes(plate, jet, chamber, h)
    return plate


def nozzle_holes(ob, outlet, pitch, h):
    s3d.hole(ob, outlet, on=s3d.ring(12, pitch + h, start=15))
    s3d.hole(ob, outlet + 2, on=s3d.ring(3, pitch, start=90))
    inlet_pitch = pitch + 5
    s3d.hole(ob, outlet + 2, on=s3d.ring(3, inlet_pitch, start=270))
    s3d.hole(
        ob,
        outlet + 5,
        depth=h / 2,
        csk=(outlet + 5, 43.6),
        on=s3d.ring(3, inlet_pitch, start=270).move(z=h / 2),
    )
    return ob


def bottom_chamber(ob, diameter, pitch, outlet, h):
    tool = s3d.at(s3d.cylinder("chamber", diameter, outlet), z=-h / 2 + h / 6)
    s3d.cut(ob, tool)
    bosses = s3d.at(
        s3d.cylinder("boss", 10, outlet), on=s3d.ring(3, pitch, start=90), z=-h / 2 + h / 6
    )
    s3d.join(ob, bosses)
    s3d.hole(ob, outlet + 2, on=s3d.ring(3, pitch, start=90))
    return ob


def spray_holes(ob, diameter, chamber, h):
    for count in range(1, 5):
        s3d.hole(
            ob,
            diameter,
            depth=h / 6,
            on=s3d.ring(6 * count, count * chamber / 9, start=90).move(z=-h / 2 + h / 6),
        )
    return ob
