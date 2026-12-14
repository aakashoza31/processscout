import sand3d as s3d
import math


def tee_handle():
    main_shaft = main_shaft_body()
    crossbar = spinning_crossbar(main_shaft, "crossbar", x=0.05, y=-44.09, z=14.98, ry=90)
    return s3d.assembly("tee_handle", main_shaft, crossbar)


def spinning_crossbar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crossbar = s3d.at(crossbar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crossbar, frame, kind="continuous")
    return crossbar


def main_shaft_body():
    handle_rod_1 = s3d.transform(handle_rod("main_shaft_piece"), x=-2.95, y=-44.09, z=59.98)
    return s3d.group("main_shaft", handle_rod_1)


def crossbar_body(name):
    crossbar_piece = s3d.transform(handle_rod(f"{name}_piece"), x=-9.1, y=44.07, z=3, ry=90, rz=101.67)
    return s3d.group(name, crossbar_piece)


def handle_rod(name, d=6, length=120):
    rod = s3d.extrude(name, s3d.circle(d), length, both=True)
    return rod
