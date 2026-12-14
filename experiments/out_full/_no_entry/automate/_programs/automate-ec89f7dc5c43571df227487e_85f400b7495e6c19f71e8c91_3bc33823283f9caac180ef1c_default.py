import math
import sand3d as s3d


def padlock():
    locking_mechanism = locking_mechanism_body()
    lock_case = case(locking_mechanism, "lock_case", x=25.42, y=-28.98, z=76.23)
    part_b_body = shackle(lock_case, "part_b_body", x=8.13, y=25.4, z=0.25)
    return s3d.assembly("padlock", locking_mechanism, lock_case, part_b_body)


def case(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lock_case = s3d.at(lock_case_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lock_case, frame, kind="continuous")
    return lock_case


def shackle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_function(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def locking_mechanism_body():
    lock_cam_piece = lock_cam("lock_cam_piece")
    lock_pin_piece = lock_pin("lock_pin_piece")
    s3d.transform(lock_cam_piece, x=25.37, y=-26.89, z=77.5)
    s3d.transform(lock_pin_piece, x=25.42, y=-28.98, z=72.42)
    return s3d.group("locking_mechanism", lock_cam_piece, lock_pin_piece)


def lock_case_body(name):
    piece = part_d(f"{name}_piece")
    s3d.transform(piece, x=-25.4, y=25.4, z=-37.97)
    return s3d.group(name, piece)


def part_b_body_function(name):
    piece = part_b(f"{name}_piece")
    s3d.transform(piece, x=0, y=25.81, z=32.13, rz=-90)
    return s3d.group(name, piece)


def lock_cam(name, t=2.54, shaft_d=10.16, relief_d=12.7, bore_d=7.62, pitch_r=6.68, relief_r=11.76):
    cx, cy = 0.05, -2.09
    offset = t / 2
    rise = math.sqrt(pitch_r**2 - offset**2)
    plate = s3d.extrude(name, s3d.circle(2 * bore_d), t, both=True)
    lobe = s3d.at(s3d.extrude("lobe", s3d.circle(shaft_d), t, both=True), x=offset, y=rise)
    mate = s3d.transform(s3d.copy(lobe), mirror="x")
    s3d.intersect(lobe, mate)
    s3d.join(plate, s3d.at(lobe, on=s3d.ring(3, 0)))
    s3d.transform(plate, x=cx, y=cy)
    reliefs(plate, relief_d, relief_r, s3d.Frame((0.09, -2.07, t / 2)))
    s3d.hole(plate, bore_d, on=s3d.Frame((cx, cy, t / 2)))
    return plate


def reliefs(ob, diameter, radius, frame):
    return s3d.hole(ob, diameter, on=s3d.ring(3, radius, start=30, on=frame))


def part_b(name, width=64.32, depth=12.7, height=64.26, bore=10.16, short_end=3.79, shoulder=12.8):
    span = (width - depth) / 2
    crest = (height - depth) / 2
    path = s3d.spline(
        [
            (-span, 0, shoulder),
            (-span * 0.78, 0, crest - depth * 0.3),
            (0, 0, crest),
            (span * 0.78, 0, crest - depth * 0.3),
            (span, 0, shoulder),
        ],
        tangents=((0, 0, 1), (0, 0, -1)),
    )
    arch = s3d.sweep(name, s3d.circle(depth), path)
    arch = s3d.shell(arch, (depth - bore) / 2, open="start end")
    left = straight_tube("short_leg", depth, bore, shoulder - short_end, -span, short_end)
    right = straight_tube("long_leg", depth, bore, shoulder + height / 2, span, -height / 2)
    return s3d.join(arch, left, right)


def straight_tube(name, diameter, bore, length, x, z):
    leg = s3d.cylinder(name, diameter, length)
    leg = s3d.hole(leg, bore)
    return s3d.at(leg, x=x, z=z)


def lock_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(7.62), 12.7, both=True))


def part_d(name, w=101.6, d=101.6, h=76.45, bevel=5.08, floor=2.54):
    body = s3d.extrude(name, s3d.rect(w, d, r=w / 4), h, both=True)
    s3d.chamfer(body, bevel, angle=45, edges="top")
    cavity(body, w, d, h, floor)
    drain(body, floor * 6)
    pilot(body, w / 10, w / 2 - w / 10 - floor * 2.8, h - floor / 10)
    return body


def cavity(body, w, d, h, floor):
    opening = s3d.rect(w * 5 / 8, d * 3 / 4, r=w / 8)
    frame = s3d.Frame((-w * 7 / 80, 0, h / 2))
    s3d.pocket(body, opening, depth=h - floor, on=frame)


def drain(body, diameter):
    s3d.hole(body, diameter)


def pilot(body, diameter, x, depth):
    s3d.hole(body, diameter, on=body.face("top").move(x=x), depth=depth)
