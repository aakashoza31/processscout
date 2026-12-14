import math
import sand3d as s3d


def crank_handle():
    cylinder = cylinder_body()
    crank = spinning_crank(cylinder, "crank", y=-25.4, z=19.1, ry=-90)
    return s3d.assembly("crank_handle", cylinder, crank)


def spinning_crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank = s3d.at(crank_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank, frame, kind="continuous")
    return crank


def cylinder_body():
    cylinder_piece = s3d.transform(cylinder("cylinder_piece"), x=0, y=-25.4, z=19.1, rx=0, ry=0, rz=0)
    return s3d.group("cylinder_body", cylinder_piece)


def crank_body(name):
    crank_piece = s3d.transform(crank_arm(f"{name}_piece"), x=0, y=25.4, z=0, rx=0, ry=90, rz=180)
    return s3d.group(name, crank_piece)


def crank_arm(name, thickness=12.7, length=88.9, height=38.1, bore_d=25.4, bore_y=25.4):
    arm = s3d.extrude(name, s3d.rect(height, length, r=bore_d / 2), thickness, both=True)
    arm = s3d.at(arm, ry=90)
    crank_bore(arm, bore_d, bore_y)
    return arm


def crank_bore(arm, diameter, offset):
    return s3d.hole(arm, diameter, on=s3d.Frame((0, offset, 0), normal=(1, 0, 0)))


def cylinder(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 101.6, both=True), ry=90)
