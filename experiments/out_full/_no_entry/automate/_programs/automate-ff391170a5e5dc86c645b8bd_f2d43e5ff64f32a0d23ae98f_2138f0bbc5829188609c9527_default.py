import math
import sand3d as s3d


def round_window_assembly():
    glass_panel = glass_panel_body()
    washer_carrier = washer(glass_panel, "washer_carrier", x=-0.01, y=57.46, z=65.64, rx=90)
    retaining_ring_carrier = spinning_carrier(washer_carrier, "retaining_ring_carrier", z=67.7, rx=-180)
    retaining_nut_carrier = spinning_carrier_(retaining_ring_carrier, "retaining_nut_carrier", z=7.7)
    return s3d.assembly(
        "round_window_assembly", glass_panel, washer_carrier, retaining_ring_carrier, retaining_nut_carrier
    )


def washer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer_carrier = s3d.at(washer_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", washer_carrier, frame, kind="continuous")
    return washer_carrier


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    retaining_ring_carrier = s3d.at(retaining_ring_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", retaining_ring_carrier, frame, kind="continuous")
    return retaining_ring_carrier


def spinning_carrier_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    retaining_nut_carrier = s3d.at(retaining_nut_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", retaining_nut_carrier, frame, kind="continuous")
    return retaining_nut_carrier


def glass_panel_body():
    window_glass_piece = window_glass("glass_panel_piece")
    window_glass_piece = s3d.transform(window_glass_piece, x=-0.01, y=52.26, z=65.64, rx=0, ry=0, rz=0)
    return s3d.group("glass_panel", window_glass_piece)


def washer_carrier_body(name):
    nylon_washer_piece = nylon_washer(f"{name}_piece")
    nylon_washer_piece = s3d.transform(nylon_washer_piece, x=0, y=0, z=41.1, rx=90, ry=0, rz=0)
    return s3d.group(name, nylon_washer_piece)


def retaining_ring_carrier_body(name):
    retaining_ring_piece = retaining_ring(f"{name}_piece")
    retaining_ring_piece = s3d.transform(retaining_ring_piece, x=0, y=0, z=3.85, rx=90, ry=0, rz=0)
    return s3d.group(name, retaining_ring_piece)


def retaining_nut_carrier_body(name):
    retaining_nut_piece = retaining_nut(f"{name}_piece")
    retaining_nut_piece = s3d.transform(retaining_nut_piece, x=0, y=0, z=-38.81, rx=-90, ry=0, rz=0)
    return s3d.group(name, retaining_nut_piece)


def window_glass(name, diameter=100, thickness=10.4):
    disk = s3d.at(s3d.cylinder("window_glass_body", diameter, thickness), y=thickness / 2, rx=90)
    s3d.chamfer(disk, 1, angle=45, edges="top bottom")
    return disk


def retaining_nut(
    name,
    outer_d=127.6,
    width=30,
    bore_d=105,
    lip_d=93.9,
    lip_t=4.2,
    chamfer=5,
    notch_w=10,
    notch_depth=5,
    pitch=6,
    thread_depth=4.5,
    axis_y=1.19,
):
    r = outer_d / 2
    ri = bore_d / 2
    lo = axis_y - width / 2
    hi = axis_y + width / 2
    shoulder = hi - lip_t
    profile = [
        (ri + chamfer - 1, lo),
        (r - chamfer, lo),
        (r, lo + chamfer),
        (r, hi - chamfer),
        (r - chamfer, hi),
        (lip_d / 2, hi),
        (lip_d / 2, shoulder),
        (ri, shoulder),
        (ri, shoulder - pitch / 2),
        (ri + thread_depth, shoulder - pitch),
        (ri, shoulder - pitch * 1.5),
        (ri + thread_depth, shoulder - pitch * 2),
        (ri, shoulder - pitch * 2.5),
        (ri + thread_depth, shoulder - pitch * 3),
        (ri, shoulder - pitch * 3.5),
    ]
    body = s3d.at(s3d.revolve(name, profile), rx=-90)
    wrench_slots(body, r, notch_w, notch_depth, width, axis_y)
    return body


def wrench_slots(body, r, width, depth, length, center):
    tool = s3d.extrude("wrench_slot", s3d.rect(depth * 2, width), length + depth, both=True)
    frames = s3d.ring(6, r, start=90, on=s3d.Frame((0, center, 0), normal=(0, 1, 0)))
    s3d.cut(body, s3d.at(tool, on=frames))


def retaining_ring(name, outer_d=103, bore_d=82, width=7.7):
    r = outer_d / 2
    b = bore_d / 2
    profile = [
        (b + 4, -width / 2),
        (r - 5.5, -width / 2),
        (r - 5.5, -0.15),
        (r - 0.5, 0.35),
        (r, 0.35),
        (r, width / 2),
        (b + 1, width / 2),
        (b, 2.85),
        (b, 0.15),
        (b + 4, -0.15),
    ]
    shape = s3d.revolve(name, profile)
    return s3d.at(shape, rx=-90)


def nylon_washer(name):
    ob = s3d.extrude(name, s3d.circle(101.5), 2.2, both=True)
    s3d.hole(ob, 79.5)
    return s3d.at(ob, rx=90)
