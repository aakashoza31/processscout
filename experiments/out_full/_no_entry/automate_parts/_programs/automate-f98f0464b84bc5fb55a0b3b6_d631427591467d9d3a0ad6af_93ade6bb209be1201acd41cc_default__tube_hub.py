import math

import sand3d as s3d


def tube_hub_alone():
    b0 = tube_hub_body()
    return s3d.assembly("tube_hub_alone", b0)


def tube_hub_body():
    return s3d.group(
        "tube_hub_body",
        s3d.transform(tube_hub("tube_hub"), x=0, y=0, z=44.46, rx=0, ry=0, rz=0),
    )


def tube_hub(
    name,
    diameter=170,
    height=50,
    bore_d=39,
    pattern_r=42.66,
    rim_r=15,
    tilt=30,
    phase=40,
    center_x=2.66,
    center_y=0.02,
    center_z=0.14,
    body_z=-0.11,
):
    body = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    body = s3d.at(body, z=body_z)
    s3d.fillet(body, rim_r, edges="top bottom")
    return angled_bores(body, bore_d, pattern_r, height, tilt, phase, center_x, center_y, center_z)


def angled_bores(body, diameter, radius, height, tilt, phase, x, y, z):
    frames = s3d.ring(3, radius, start=phase, on=s3d.Frame((x, y, z)))
    frames = [frame.turn(ry=tilt, rz=180 - phase) for frame in frames]
    return s3d.hole(body, diameter, on=frames)
