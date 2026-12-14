import sand3d as s3d
import math


def perforated_strap_assembly():
    fixed_strap = fixed_strap_body()
    pivoting_strap = strap(fixed_strap, "pivoting_strap", x=-457.17, y=0.02, z=38.08, ry=90)
    return s3d.assembly("perforated_strap_assembly", fixed_strap, pivoting_strap)


def strap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_strap = s3d.at(pivoting_strap_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_strap, frame, kind="continuous")
    return pivoting_strap


def fixed_strap_body():
    perforated_strap_2 = s3d.transform(perforated_strap("perforated_strap_2"), x=0.03, y=0.02, z=20.46, rz=180)
    return s3d.group("fixed_strap", perforated_strap_2)


def pivoting_strap_body(name):
    piece = s3d.transform(perforated_strap(f"{name}_piece"), x=-17.62, y=0, z=457.2, ry=-90, rz=180)
    return s3d.group(name, piece)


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
    curl = s3d.at(s3d.tube(name + "_curl", width, width - 2 * wall, length), ry=90, x=-length / 2, z=curl_z)
    s3d.join(plate, curl)
    s3d.hole(plate, 3, on=s3d.grid(7, 1, length * 0.14).move(y=-width / 2).turn(rx=90), depth=width)
    return plate
