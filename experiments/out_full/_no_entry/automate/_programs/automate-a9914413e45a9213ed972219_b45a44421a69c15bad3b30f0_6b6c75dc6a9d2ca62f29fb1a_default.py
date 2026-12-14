import math
import sand3d as s3d


def pivoting_rockers():
    fixed_rocker = fixed_rocker_body()
    swinging_rocker = spinning_rocker(fixed_rocker, "swinging_rocker", y=0.04, z=100, rx=90)
    return s3d.assembly("pivoting_rockers", fixed_rocker, swinging_rocker)


def spinning_rocker(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rocker = s3d.at(swinging_rocker_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rocker, frame, kind="continuous")
    return rocker


def fixed_rocker_body():
    rocker_1 = s3d.transform(rocker("rocker_1"), x=125, y=0.04, z=150, rx=0, ry=0, rz=0)
    return s3d.group("fixed_rocker", rocker_1)


def swinging_rocker_body(name):
    piece = s3d.transform(rocker(f"{name}_piece"), x=-125, y=-50, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def rocker(name, width=250, depth=40, height=100, radius=128.125):
    center_z = -78.12
    body = s3d.at(s3d.cylinder("arc", 2 * radius, depth), rx=90, y=depth / 2, z=center_z)
    lower = s3d.at(s3d.extrude("lower", s3d.rect(width * 2, depth * 2), 2 * radius, both=True), z=-50 - radius)
    return s3d.cut(body, lower)
