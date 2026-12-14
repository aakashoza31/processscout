import math

import sand3d as s3d


def pump_handle_alone():
    b0 = pump_handle_body()
    return s3d.assembly("pump_handle_alone", b0)


def pump_handle_body():
    return s3d.group(
        "pump_handle_body",
        s3d.transform(pump_handle("pump_handle"), x=0, y=0, z=2.57, rx=0, ry=0, rz=0),
    )


def pump_handle(name, thickness=0.508, length=13.67, height=5.135, end_d=2.29):
    radius = end_d / 2
    end_y = length / 2 - radius
    end_z = -height / 2 + radius
    bend_y = -2.61
    profile = s3d.poly(
        [
            (-length / 2, 1.53),
            (-5.39, height / 2),
            (bend_y, -height / 2 + end_d),
            (end_y, -height / 2 + end_d),
            s3d.arc(center=(end_y, end_z), r=radius, start=90, end=-90),
            (bend_y, -height / 2),
            (-4.19, -2.065),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90, rz=90)
