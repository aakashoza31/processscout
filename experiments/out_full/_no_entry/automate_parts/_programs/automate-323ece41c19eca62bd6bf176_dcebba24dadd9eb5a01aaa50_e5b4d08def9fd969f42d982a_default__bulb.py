import math

import sand3d as s3d


def bulb_alone():
    b0 = bulb_body()
    return s3d.assembly("bulb_alone", b0)


def bulb_body():
    return s3d.group(
        "bulb_body",
        s3d.transform(bulb("bulb"), x=0, y=0, z=24.05, rx=0, ry=0, rz=0),
    )


def bulb(
    name,
    d=49.5,
    height=48.1,
    rim_h=2.6,
    shoulder_z=2.95,
    neck_h=13.6,
    neck_w=17.5,
    neck_depth=11.8,
    pin_d=1.4,
    pin_length=7.5,
    pin_pitch=5.5,
):
    base_z = -height / 2
    rim = s3d.at(s3d.extrude(name, s3d.circle(d), rim_h), z=base_z)
    dome = reflector("reflector", d, base_z + rim_h, shoulder_z)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(neck_w, neck_depth), neck_h, taper=2), z=shoulder_z)
    pins = s3d.at(
        s3d.cylinder("pin", pin_d, pin_length), on=s3d.grid(2, 1, pin_pitch), z=shoulder_z + neck_h
    )
    return s3d.join(rim, dome, neck, pins)


def reflector(name, d, bottom, top):
    h = top - bottom
    curve = s3d.spline(
        [
            (d * 0.465, bottom),
            (d * 0.445, bottom + h * 0.25),
            (d * 0.36, bottom + h * 0.65),
            (d * 0.215, top),
        ]
    )
    outline = s3d.poly([(0, bottom), (d * 0.465, bottom), curve, (0, top)])
    return s3d.revolve(name, outline)
