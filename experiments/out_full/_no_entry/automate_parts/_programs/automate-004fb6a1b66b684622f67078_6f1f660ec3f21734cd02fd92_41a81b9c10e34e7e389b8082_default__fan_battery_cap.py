import math

import sand3d as s3d


def fan_battery_cap_alone():
    b0 = fan_battery_cap_body()
    return s3d.assembly("fan_battery_cap_alone", b0)


def fan_battery_cap_body():
    return s3d.group(
        "fan_battery_cap_body",
        s3d.transform(fan_battery_cap("fan_battery_cap"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def fan_battery_cap(name, w=45.01, d=30.01, t=4):
    plate = s3d.extrude(name, s3d.ellipse(w, d), t, both=True)
    ends = s3d.grid(2, 1, 35.5)
    s3d.hole(plate, 5.6, depth=3, on=ends)
    s3d.hole(plate, 2.5, depth=1, on=ends.move(z=3))
    s3d.chamfer(plate, 1, edges="bottom")
    return plate
