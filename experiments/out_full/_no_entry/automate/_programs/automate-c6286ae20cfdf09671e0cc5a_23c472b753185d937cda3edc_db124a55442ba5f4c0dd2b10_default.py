import sand3d as s3d
import math


def articulated_linkage():
    fixed_pivot = fixed_pivot_body()
    rocker_link = link(fixed_pivot, "rocker_link", x=127.5, y=-40, z=25, rx=-90)
    coupling_pin = pin(rocker_link, "coupling_pin", x=-110)
    lever = crank_arm(coupling_pin, "lever", z=50)
    return s3d.assembly("articulated_linkage", fixed_pivot, rocker_link, coupling_pin, lever)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(rocker_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(coupling_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def fixed_pivot_body():
    pivot_pin_2 = s3d.transform(pivot_pin("pivot_pin_2"), x=127.5, y=10, z=25, rx=0, ry=0, rz=0)
    return s3d.group("fixed_pivot", pivot_pin_2)


def rocker_link_body(name):
    block = s3d.transform(pivot_block(f"{name}_pivot_block"), x=20, y=-70, z=0, rx=90, ry=0, rz=0)
    bar = s3d.transform(connecting_link(f"{name}_connecting_link"), x=-55, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, block, bar)


def coupling_pin_body(name):
    piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=50, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def lever_body(name):
    piece = s3d.transform(lever_plate(f"{name}_piece"), x=-80, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.0), 100.0, both=True), rx=90)


def lever_plate(name, w=200, t=10, h=50, bore_d=12, bore_x=80):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, rx=90))
    return plate


def pivot_block(name):
    return s3d.extrude(name, s3d.rect(30.0, 40.0), 120.0, both=True)


def connecting_link(name, length=150, width=20, height=20, bore_d=12, pitch=110):
    bar = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.hole(bar, bore_d, on=s3d.grid(2, 1, pitch, 0).turn(rx=90))
    return bar
