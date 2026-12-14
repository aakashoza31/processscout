import math

import sand3d as s3d


def perforated_strap_alone():
    b0 = perforated_strap_body()
    return s3d.assembly("perforated_strap_alone", b0)


def perforated_strap_body():
    return s3d.group(
        "perforated_strap_body",
        s3d.transform(perforated_strap("perforated_strap"), x=0, y=0, z=20.48, rx=0, ry=0, rz=0),
    )


def perforated_strap(name, length=914.4, width=5.72, height=40.96):
    wall = width / 2 - 1.585
    curl_radius = width / 2
    curl_z = height / 2 - curl_radius
    plate_height = curl_z + height / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(length, wall), plate_height, both=True),
        y=-width / 2 + wall / 2,
        z=-height / 2 + plate_height / 2,
    )
    curl = s3d.at(
        s3d.tube(name + "_curl", width, width - 2 * wall, length), ry=90, x=-length / 2, z=curl_z
    )
    s3d.join(plate, curl)
    s3d.hole(plate, 3, on=s3d.grid(7, 1, length * 0.14).move(y=-width / 2).turn(rx=90), depth=width)
    return plate
