import sand3d as s3d
import math


def cam_follower():
    cam_support = cam_support_body()
    follower = spinning_follower(cam_support, "follower", x=-18.25, y=-19.1, z=76.62, rx=-90)
    return s3d.assembly("cam_follower", cam_support, follower)


def spinning_follower(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    follower = s3d.at(follower_body(name), on=frame)
    s3d.joint(f"{name}_spin", follower, frame, kind="continuous")
    return follower


def cam_support_body():
    cam_piece = cam("cam_support_piece")
    cam_piece = s3d.transform(cam_piece, x=0.02, y=-3.86, z=53.06, rx=0, ry=0, rz=0)
    return s3d.group("cam_support", cam_piece)


def follower_body(name):
    follower_piece = follower_roller(f"{name}_piece")
    follower_piece = s3d.transform(follower_piece, x=0, y=0, z=19.05, rx=90, ry=0, rz=0)
    return s3d.group(name, follower_piece)


def follower_roller(name):
    return s3d.at(s3d.extrude(name, s3d.circle(16.51), 50.8, both=True), rx=90)


def cam(name, width=99.38, thickness=30.48, height=106.19, bore_d=17.65):
    outline = s3d.poly(
        [
            (-width * 0.206, height / 2),
            (width * 0.34, height * 0.30),
            (width / 2, height * 0.045),
            (width * 0.465, -height * 0.385),
            (-width * 0.14, -height / 2),
            (-width / 2, -height * 0.23),
            (-width * 0.42, height * 0.13),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, bore_d, on=(-18.27, 23.56))
    return s3d.at(plate, rx=90)
