import math

import sand3d as s3d


def left_temple_alone():
    b0 = left_temple_body()
    return s3d.assembly("left_temple_alone", b0)


def left_temple_body():
    return s3d.group(
        "left_temple_body",
        s3d.transform(left_temple("left_temple"), x=0, y=0, z=2.96, rx=0, ry=0, rz=0),
    )


def left_temple(
    name,
    length=130.16,
    width=29.51,
    thickness=5.92,
    skin=2.6,
    edge_r=1,
    hinge_d=4.4,
    bore_d=1.75,
    pitch=6.8,
):
    half = length / 2
    bottom = -thickness / 2
    outline = s3d.poly(
        [
            (-half, width / 2),
            (27.08, 10.64),
            s3d.spline(
                [(27.08, 10.64), (36, 9), (43, 5), (55.16, -5.47)], tangents=((1, 0), (0.75, -0.66))
            ),
            (half, -12.5),
            (half, -14),
            (61.34, -14.33),
            (40.3, 0.2),
            s3d.spline([(40.3, 0.2), (34, 3.9), (27.08, 5.15)], tangents=((-0.75, 0.66), (-1, 0))),
            (-half, 5.15),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, skin), z=bottom)
    s3d.fillet(body, edge_r, edges="top bottom")
    return hinge_ears(body, half, bottom, skin, hinge_d, bore_d, pitch)


def hinge_ears(body, half, bottom, skin, hinge_d, bore_d, pitch):
    x = -half + hinge_d / 2
    z = 0.75
    profile = s3d.poly(
        [
            (x - hinge_d / 2, bottom),
            (x + 5.72, bottom),
            (x + 5.72, bottom + skin),
            (x + hinge_d / 2, z),
            s3d.arc(center=(x, z), r=hinge_d / 2, start=0, end=180),
        ]
    )
    ear = s3d.extrude("hinge", profile, 2.3)
    ear = s3d.at(ear, rx=90, y=7.45)
    other = s3d.transform(s3d.copy(ear), y=pitch)
    s3d.join(body, ear, other)
    s3d.hole(body, bore_d, on=s3d.Frame((x, 16, z), normal=(0, -1, 0)))
    return body
