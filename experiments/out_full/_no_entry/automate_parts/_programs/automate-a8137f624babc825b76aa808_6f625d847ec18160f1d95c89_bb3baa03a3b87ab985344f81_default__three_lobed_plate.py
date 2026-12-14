import math

import sand3d as s3d


def three_lobed_plate_alone():
    b0 = three_lobed_plate_body()
    return s3d.assembly("three_lobed_plate_alone", b0)


def three_lobed_plate_body():
    return s3d.group(
        "three_lobed_plate_body",
        s3d.transform(three_lobed_plate("three_lobed_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def three_lobed_plate(
    name,
    thickness=10,
    lobe_d=20,
    hole_d=6,
    pitch=32.85,
    relief_pitch=25.94,
    relief_d=40,
    edge_r=2,
    cy=-8.21,
):
    frame = s3d.Frame((0, cy, 0))
    outline = lobed_outline(pitch, lobe_d / 2, relief_pitch, relief_d / 2)
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), y=cy)
    plate = s3d.hole(plate, hole_d, on=s3d.ring(3, pitch, start=90, on=frame))
    plate = s3d.fillet(plate, edge_r, edges="top bottom")
    return plate


def lobed_outline(pitch, radius, relief_pitch, relief_radius):
    x = math.sqrt(3) * pitch / 2
    q = math.sqrt(3) * relief_pitch / 2
    a = math.degrees(math.atan2(pitch - relief_pitch / 2, q))
    turn = 360 / 3
    return s3d.poly(
        [
            s3d.arc(center=(0, pitch), r=radius, start=-a, end=180 + a),
            s3d.arc(center=(-q, relief_pitch / 2), r=relief_radius, start=a, end=a - turn),
            s3d.arc(center=(-x, -pitch / 2), r=radius, start=turn - a, end=180 + a + turn),
            s3d.arc(center=(0, -relief_pitch), r=relief_radius, start=a + turn, end=a),
            s3d.arc(center=(x, -pitch / 2), r=radius, start=2 * turn - a, end=180 + a + 2 * turn),
            s3d.arc(
                center=(q, relief_pitch / 2), r=relief_radius, start=a + 2 * turn, end=a + turn
            ),
        ]
    )
