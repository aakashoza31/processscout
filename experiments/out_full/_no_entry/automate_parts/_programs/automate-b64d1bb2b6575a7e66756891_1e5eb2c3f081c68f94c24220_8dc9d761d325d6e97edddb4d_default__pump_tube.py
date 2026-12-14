import math

import sand3d as s3d


def pump_tube_alone():
    b0 = pump_tube_body()
    return s3d.assembly("pump_tube_alone", b0)


def pump_tube_body():
    return s3d.group(
        "pump_tube_body",
        s3d.transform(pump_tube("pump_tube"), x=0, y=0, z=23.02, rx=0, ry=0, rz=0),
    )


def pump_tube(
    name,
    length=215,
    width=40,
    height=45,
    bore_d=20,
    inlet_d=30,
    relief_d=35.3,
    outlet_d=28,
    inlet_depth=15,
    outlet_depth=30,
    lower_bevel=5,
    upper_bevel=3.5,
    upper_drop=12,
):
    body = s3d.extrude(
        name,
        s3d.poly(
            [
                (-width / 2, -height / 2 + lower_bevel),
                (-width / 2 + lower_bevel, -height / 2),
                (width / 2 - lower_bevel, -height / 2),
                (width / 2, -height / 2 + lower_bevel),
                (width / 2, height / 2 - upper_drop),
                (width / 2 - upper_bevel, height / 2),
                (-width / 2 + upper_bevel, height / 2),
                (-width / 2, height / 2 - upper_drop),
            ]
        ),
        length,
        both=True,
    )
    body = s3d.at(body, rx=90)
    body = axial_bores(body, bore_d, outlet_d, outlet_depth)
    body = inlet_relief(body, inlet_d, relief_d, inlet_depth, length)
    return body


def axial_bores(body, bore_d, outlet_d, outlet_depth):
    body = s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return s3d.hole(body, outlet_d, depth=outlet_depth, on=s3d.bbox(body, "+Y"))


def inlet_relief(body, inlet_d, relief_d, depth, length):
    a = math.degrees(math.acos(inlet_d / (2 * relief_d)))
    profile = s3d.poly(
        [
            s3d.arc(r=inlet_d / 2, start=-60, end=60),
            s3d.arc(r=relief_d / 2, start=a, end=180 - a),
            s3d.arc(r=inlet_d / 2, start=120, end=240),
            s3d.arc(r=relief_d / 2, start=180 + a, end=360 - a),
        ]
    )
    return s3d.pocket(body, profile, depth=depth, on=s3d.bbox(body, "-Y"))
