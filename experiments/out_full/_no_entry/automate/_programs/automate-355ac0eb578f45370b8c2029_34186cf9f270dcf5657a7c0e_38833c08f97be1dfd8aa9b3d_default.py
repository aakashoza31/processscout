import math
import sand3d as s3d


def hand_crank():
    handle_mount = handle_mount_body()
    handwheel = spinning_handwheel(handle_mount, "handwheel", x=-10, z=100.4, ry=90)
    return s3d.assembly("hand_crank", handle_mount, handwheel)


def spinning_handwheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handwheel = s3d.at(handwheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", handwheel, frame, kind="continuous")
    return handwheel


def handle_mount_body():
    crank_handle_piece = s3d.transform(crank_handle("crank_handle_piece"), x=-5, y=0, z=100.4, rx=90, ry=0, rz=-90)
    return s3d.group("handle_mount", crank_handle_piece)


def handwheel_body(name):
    spoked_handwheel_piece = s3d.transform(spoked_handwheel(f"{name}_piece"), x=0, y=0, z=10, rx=180, ry=0, rz=90.22)
    return s3d.group(name, spoked_handwheel_piece)


def crank_handle(name, d=20, length=30, bore_d=6.34, cross_d=5, cross_z=-5):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d)
    cross_bore(body, cross_d, cross_z)
    return body


def cross_bore(body, diameter, height):
    frame = s3d.Frame((0, 0, height), normal=(0, 1, 0))
    s3d.hole(body, diameter, on=frame)


def spoked_handwheel(name, outer_d=200, bore_d=150, thickness=40, hub_d=20):
    inner_r = bore_d / 2
    hub_r = hub_d / 2
    spoke_w = thickness / 4
    spoke_l = inner_r - hub_r + 2
    spoke_center = (inner_r + hub_r) / 2

    rim = s3d.extrude("rim", s3d.circle(outer_d), thickness)
    s3d.hole(rim, bore_d)

    spoke = s3d.at(
        s3d.extrude("spoke", s3d.rect(spoke_l, spoke_w), thickness),
        x=spoke_center,
    )
    left = s3d.transform(s3d.copy(spoke), mirror="x")
    cross = s3d.transform(s3d.copy(spoke), rz=90)
    cross_left = s3d.transform(s3d.copy(left), rz=90)

    wheel = s3d.join(rim, spoke, left, cross, cross_left)
    hub = s3d.extrude("hub", s3d.circle(hub_d), thickness)
    s3d.hole(hub, 6.34)
    wheel = s3d.join(wheel, hub)

    return s3d.transform(wheel, z=-20)
