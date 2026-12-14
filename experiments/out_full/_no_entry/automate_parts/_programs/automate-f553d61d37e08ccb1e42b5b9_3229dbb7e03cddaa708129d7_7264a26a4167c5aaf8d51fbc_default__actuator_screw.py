import math

import sand3d as s3d


def actuator_screw_alone():
    b0 = actuator_screw_body()
    return s3d.assembly("actuator_screw_alone", b0)


def actuator_screw_body():
    return s3d.group(
        "actuator_screw_body",
        s3d.transform(actuator_screw("actuator_screw"), x=0, y=0, z=39.73, rx=0, ry=0, rz=0),
    )


def actuator_screw(name, length=79.45, flange_d=17.75, base_d=14.25, stem_d=11, tip_d=5.97):
    bottom = -length / 2
    collar_bottom = -27.45
    collar_top = -21.92
    taper_bottom = -19.5
    stem_bottom = -7.45
    stem_top = 6.55
    shoulder = 9.05
    neck = 17.05
    tip_base = 21.8
    step = 30.8
    end_step = 34.8
    top = length / 2
    outline = [
        (0, -34.45),
        (3, -34.45),
        (11.71 / 2, bottom),
        (base_d / 2, bottom),
        (base_d / 2, collar_bottom),
        (flange_d / 2, collar_bottom + 0.51),
        (flange_d / 2, collar_top),
        (6.36, taper_bottom),
        (stem_d / 2, stem_bottom),
        (stem_d / 2, stem_top),
        (5, shoulder),
        (5, neck),
        (4.2, tip_base),
        (4.2, step),
        (6.97 / 2, step),
        (6.97 / 2, end_step),
        (tip_d / 2, end_step),
        (tip_d / 2, top),
        (0, top),
    ]
    body = s3d.revolve(name, outline)
    body = top_bore(body, 3.5, 15)
    body = bottom_bores(body, bottom)
    return body


def top_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=s3d.bbox(body, "+Z"))


def bottom_bores(body, bottom):
    body = s3d.transform(body, ry=180)
    body = s3d.hole(body, 5, depth=0.55 - bottom, on=s3d.bbox(body, "+Z"))
    body = s3d.hole(body, 6, depth=-9.45 - bottom, on=s3d.bbox(body, "+Z"))
    return s3d.transform(body, ry=180)
