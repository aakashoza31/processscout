import sand3d as s3d
import math


def pivoting_tray_rack():
    main_pivot_rod = main_pivot_rod_body()
    tray_stack = tray_rack(main_pivot_rod, "tray_stack", x=3.7, z=529.8, rx=90, ry=-1.71)
    near_pivot_rod = tray_pivot(tray_stack, "near_pivot_rod", x=-14.9, y=-499.78)
    middle_pivot_rod = tray_pivot(tray_stack, "middle_pivot_rod", x=14.9, y=499.78)
    far_pivot_rod = tray_pivot(tray_stack, "far_pivot_rod", x=29.8, y=999.56)
    return s3d.assembly(
        "pivoting_tray_rack", main_pivot_rod, tray_stack, near_pivot_rod, middle_pivot_rod, far_pivot_rod
    )


def tray_rack(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tray_stack = s3d.at(tray_stack_body(name), on=frame)
    s3d.joint(f"{name}_spin", tray_stack, frame, kind="continuous")
    return tray_stack


def tray_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_rod = s3d.at(pivot_rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", pivot_rod, frame, kind="continuous")
    return pivot_rod


def main_pivot_rod_body():
    pivot_rod_1 = s3d.transform(pivot_rod("main_pivot_rod_piece"), x=3.7, z=529.8)
    return s3d.group("main_pivot_rod", pivot_rod_1)


def tray_stack_body(name):
    tray_1 = s3d.transform(tray(f"{name}_tray_1"), x=0, y=125, rx=-90)
    tray_2 = s3d.transform(tray(f"{name}_tray_2"), x=14.9, y=624.78, rx=-90)
    tray_3 = s3d.transform(tray(f"{name}_tray_3"), x=29.8, y=1124.56, rx=-90)
    tray_4 = s3d.transform(tray(f"{name}_tray_4"), x=-14.9, y=-374.78, rx=-90)
    return s3d.group(name, tray_1, tray_2, tray_3, tray_4)


def pivot_rod_body(name):
    piece = s3d.transform(pivot_rod(f"{name}_piece"), rx=90)
    return s3d.group(name, piece)


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(50.0), 1200.0, both=True), rx=90)


def tray(name, length=2000, width=1000, height=250, wall=50, floor=50, bore=50):
    outer = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    cavity = s3d.extrude("cavity", s3d.rect(length - 2 * wall, width - 2 * wall), height - floor, both=True)
    cavity = s3d.at(cavity, z=floor / 2)
    tray = s3d.cut(outer, cavity)
    s3d.hole(tray, bore, on=s3d.Frame((0, -width / 2, -height / 2), normal=(0, 1, 0)), depth=width)
    return tray
