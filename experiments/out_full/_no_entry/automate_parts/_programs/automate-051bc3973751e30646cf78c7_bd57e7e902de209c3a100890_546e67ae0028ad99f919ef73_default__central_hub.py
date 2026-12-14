import math

import sand3d as s3d


def central_hub_alone():
    b0 = central_hub_body()
    return s3d.assembly("central_hub_alone", b0)


def central_hub_body():
    return s3d.group(
        "central_hub_body",
        s3d.transform(central_hub("central_hub"), x=0, y=0, z=52.66, rx=0, ry=0, rz=0),
    )


def central_hub(name, width=91.31, depth=50.8, height=105.33, bore_d=25.4):
    half_width = width / 2
    half_height = height / 2
    profile = s3d.poly(
        [
            (0, half_height),
            (half_width, half_height / 2),
            (half_width, -half_height / 2),
            (0, -half_height),
            (-half_width, -half_height / 2),
            (-half_width, half_height / 2),
        ]
    )
    hub = s3d.extrude(name, profile, depth, both=True)
    hub = s3d.at(hub, rx=90)
    s3d.hole(hub, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    return hub
