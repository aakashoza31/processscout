import math
import sand3d as s3d


def bayonet_coupling():
    fixed_lock_ring = fixed_lock_ring_body()
    rotating_socket = socket(fixed_lock_ring, "rotating_socket", z=45)
    return s3d.assembly("bayonet_coupling", fixed_lock_ring, rotating_socket)


def socket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_socket = s3d.at(rotating_socket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_socket, frame, kind="continuous")
    return rotating_socket


def fixed_lock_ring_body():
    piece = bayonet_lock_ring("fixed_lock_ring_piece")
    piece = s3d.transform(piece, x=0, y=0, z=5, rx=0, ry=0, rz=-45)
    return s3d.group("fixed_lock_ring", piece)


def rotating_socket_body(name):
    piece = bayonet_socket(f"{name}_piece")
    piece = s3d.transform(piece, x=4.25, y=0, z=-22.5, rx=0, ry=0, rz=-90)
    return s3d.group(name, piece)


def bayonet_socket(
    name,
    body_d=72.6,
    bore_d=52,
    body_h=38,
    collar_d=63.5,
    collar_h=7,
    ear_d=89.6,
    ear_h=5.26,
    ear_angle=40,
    axis_y=-4.25,
):
    height = body_h + collar_h
    bottom = -height / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h), y=axis_y, z=bottom)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_h), y=axis_y, z=bottom + body_h)
    body = s3d.join(body, collar)
    body = add_ears(body, collar_d, ear_d, ear_h, ear_angle, bottom, axis_y)
    return axial_bore(body, bore_d, axis_y)


def add_ears(body, root_d, ear_d, ear_h, ear_angle, bottom, axis_y):
    profile = s3d.poly([(root_d / 2, 0), (ear_d / 2, 0), (ear_d / 2, ear_h), (root_d / 2, ear_h)])
    ear = s3d.revolve("bayonet_ear", profile, angle=ear_angle)
    ears = s3d.at(ear, on=s3d.ring(3, 0, start=90 - ear_angle / 2, on=s3d.Frame((0, axis_y, bottom))))
    return s3d.join(body, ears)


def axial_bore(body, bore_d, axis_y):
    return s3d.hole(body, bore_d, on=s3d.Frame((0, axis_y, 0)))


def bayonet_lock_ring(
    name,
    d=110,
    h=10,
    outer_bore=90.4,
    inner_bore=73.4,
    hole_d=4.5,
    pitch_r=50,
    csk_d=8.96,
    phase=10,
    lug_start=-5,
    upper_sweep=70,
    lower_sweep=30,
):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    body = s3d.hole(body, outer_bore)
    upper = lug_sector("upper_lug", inner_bore / 2, outer_bore / 2, lug_start, upper_sweep, h / 2)
    lower = lug_sector("lower_lug", inner_bore / 2, outer_bore / 2, lug_start, lower_sweep, h / 2)
    lower = s3d.at(lower, z=-h / 2)
    body = s3d.join(body, s3d.at(upper, on=s3d.ring(3, 0)), s3d.at(lower, on=s3d.ring(3, 0)))
    return mounting_holes(body, hole_d, csk_d, pitch_r, phase)


def lug_sector(name, ri, ro, start, sweep, height):
    end = start + sweep
    a = math.radians(start)
    b = math.radians(end)
    profile = s3d.poly(
        [
            (ri * math.cos(a), ri * math.sin(a)),
            (ro * math.cos(a), ro * math.sin(a)),
            s3d.arc((0, 0), ro, start=start, end=end),
            (ri * math.cos(b), ri * math.sin(b)),
            s3d.arc((0, 0), ri, start=end, end=start),
        ]
    )
    return s3d.extrude(name, profile, height)


def mounting_holes(body, diameter, countersink, radius, phase):
    return s3d.hole(body, diameter, on=s3d.ring(6, radius, start=phase), csk=(countersink, 90))
