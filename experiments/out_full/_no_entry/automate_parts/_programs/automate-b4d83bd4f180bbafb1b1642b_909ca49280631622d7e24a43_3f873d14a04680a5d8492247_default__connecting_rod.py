import math

import sand3d as s3d


def connecting_rod_alone():
    b0 = connecting_rod_body()
    return s3d.assembly("connecting_rod_alone", b0)


def connecting_rod_body():
    return s3d.group(
        "connecting_rod_body",
        s3d.transform(connecting_rod("connecting_rod"), x=0, y=0, z=52.39, rx=0, ry=0, rz=0),
    )


def connecting_rod(name, length=104.78, width=31.75, thickness=25.4):
    top_z = (length - thickness) / 2
    bottom_z = (width - length) / 2
    spacing = top_z - bottom_z
    top_frame = s3d.Frame((0, 0, top_z), normal=(0, 1, 0))
    bottom_frame = s3d.Frame((0, 0, bottom_z), normal=(0, 1, 0))
    rod = s3d.extrude(name, s3d.circle(thickness), thickness, both=True, on=top_frame)
    eye = s3d.extrude("big_eye", s3d.circle(width), thickness, both=True, on=bottom_frame)
    shank = rounded_shank(
        "shank", thickness * 0.75, thickness / 2, thickness / 4, thickness / 20, spacing
    )
    shank = s3d.at(shank, z=(top_z + bottom_z) / 2)
    rod = s3d.join(rod, eye, shank)
    eye_bore(rod, thickness * 0.4, top_frame)
    eye_bore(rod, thickness / 2, bottom_frame)
    return rod


def rounded_shank(name, width, depth, web, radius, length):
    x = width / 2
    y = depth / 2
    a = web / 2
    outline = s3d.poly(
        [
            (-x, -y),
            (-a, -y),
            (-a, -a),
            (a, -a),
            (a, -y),
            (x, -y),
            (x, y),
            (a, y),
            (a, a),
            (-a, a),
            (-a, y),
            (-x, y),
        ],
        fillet=radius,
    )
    return s3d.extrude(name, outline, length, both=True)


def eye_bore(rod, diameter, frame):
    return s3d.hole(rod, diameter, on=frame)
