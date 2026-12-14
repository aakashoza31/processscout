import math

import sand3d as s3d


def perforated_rail_alone():
    b0 = perforated_rail_body()
    return s3d.assembly("perforated_rail_alone", b0)


def perforated_rail_body():
    return s3d.group(
        "perforated_rail_body",
        s3d.transform(perforated_rail("perforated_rail"), x=0, y=0, z=32.98, rx=0, ry=0, rz=0),
    )


def perforated_rail(
    name,
    width=30.62,
    length=609.6,
    height=65.95,
    thickness=19.05,
    bore_d=9.53,
    pitch=25.4,
    tilt=10.8,
):
    span = length - pitch * 1.5
    rise = pitch
    web_height = (height - thickness * math.sin(math.radians(tilt))) / math.cos(math.radians(tilt))
    outline = s3d.poly(
        [
            (-length / 2, 0),
            (-span / 2, 0),
            s3d.arc(through=(0, rise), to=(span / 2, 0)),
            (length / 2, 0),
            (length / 2, web_height),
            (-length / 2, web_height),
        ]
    )
    rail = s3d.extrude(name, outline, thickness, both=True)
    rail = s3d.at(rail, rx=90, rz=90)
    rail = s3d.transform(rail, z=-web_height / 2)
    rail = drill_rows(rail, thickness, pitch, bore_d, web_height)
    return s3d.transform(rail, ry=-tilt)


def drill_rows(rail, thickness, pitch, bore_d, web_height):
    side = s3d.Frame(
        (thickness / 2, 0, pitch * 1.5 - web_height / 2), normal=(1, 0, 0), up=(0, 0, 1)
    )
    return s3d.hole(rail, bore_d, on=s3d.grid(21, 2, pitch, pitch / 2, on=side))
