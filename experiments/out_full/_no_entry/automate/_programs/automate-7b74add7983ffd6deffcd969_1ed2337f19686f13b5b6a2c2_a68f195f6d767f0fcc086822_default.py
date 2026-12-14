import math
import sand3d as s3d


def handled_ring():
    halter4 = halter4_body()
    inner_ring_carriage = carriage(halter4, "inner_ring_carriage", x=20.22, y=-170.11, z=7.75, ry=-90)
    handle = sliding_spinning_handle(halter4, "handle", x=15.22, y=36.39, z=9.75)
    return s3d.assembly("handled_ring", halter4, inner_ring_carriage, handle)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_ring_carriage = s3d.at(inner_ring_carriage_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_slide", inner_ring_carriage, frame, kind="prismatic", range=(-20.5, 20.5))
    s3d.joint(f"{name}_spin", inner_ring_carriage, frame, kind="continuous")
    return inner_ring_carriage


def sliding_spinning_handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handle = s3d.at(handle_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_slide", handle, frame, kind="prismatic", range=(-0.1, 0.1))
    s3d.joint(f"{name}_spin", handle, frame, kind="continuous")
    return handle


def halter4_body():
    outer_ring_piece = outer_ring("outer_ring_piece")
    outer_ring_piece = s3d.transform(outer_ring_piece, x=0.22, y=-67.67, z=9.75)
    return s3d.group("halter4_body", outer_ring_piece)


def inner_ring_carriage_body(name):
    inner_ring_piece = inner_ring(f"{name}_piece")
    inner_ring_piece = s3d.transform(inner_ring_piece, x=-0.7, y=100.6, z=20.2, ry=90, rz=180)
    return s3d.group(name, inner_ring_piece)


def handle_body(name):
    handle_grip_piece = handle_grip(f"{name}_piece")
    handle_grip_piece = s3d.transform(handle_grip_piece, x=-15, y=67.78, z=0)
    return s3d.group(name, handle_grip_piece)


def outer_ring(name, outer_d=194.1, height=12.1, inner_d=170):
    ring = s3d.at(s3d.tube("outer_rail", outer_d, outer_d - 3, height), y=2.06, z=-height / 2)
    inner = s3d.at(s3d.tube("inner_rail", inner_d + 4, inner_d, height), y=2.06, z=-height / 2)
    s3d.join(ring, inner)
    web = s3d.extrude("diagonal_web", s3d.rect(15, 1.2), height, both=True)
    webs = s3d.at(web, on=s3d.ring(44, 90.8).move(y=2.06))
    s3d.join(ring, webs)
    ear = s3d.extrude("mounting_ear", s3d.rect(28, 12), 4, both=True)
    ear = s3d.at(ear, y=-101, z=-4)
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    s3d.join(ring, ear, twin)
    s3d.hole(ring, 5, on=s3d.Frame((0, -102.44, -2), normal=(1, 0, 0)), depth=40)
    return ring


def inner_ring(name, outside=189.6, bore=165.6, height=14, center_y=-3.9):
    web_d = bore + 4
    web_h = height - 2
    web = s3d.extrude(name, s3d.circle(web_d), web_h, both=True)
    s3d.hole(web, bore)
    web = s3d.at(web, z=-1)
    flange = s3d.extrude("flange", s3d.circle(outside), 2, both=True)
    s3d.hole(flange, web_d)
    flange = s3d.at(flange, z=height / 2 - 1)
    tab = s3d.extrude("tab", s3d.rect(43.4, 24), 2, both=True)
    tab = s3d.at(tab, y=96, z=height / 2 - 1)
    s3d.join(web, flange, tab)
    return s3d.at(web, y=center_y)


def handle_grip(name, w=46.65, length=143.56, t=12, hole_d=11, boss_d=30):
    end_y = length / 2 - boss_d / 2
    join_y = 47.3
    join_x = math.sqrt((boss_d / 2) ** 2 - (join_y - end_y) ** 2)
    theta = math.degrees(math.atan2(join_y - end_y, join_x))
    half = s3d.poly(
        [
            (0, -length / 2),
            (w / 2, -length / 2),
            (w / 2, -63.78),
            s3d.spline(
                [(w / 2, -63.78), (16, -52), (11.48, -33.22), (14.5, -10), (15.12, 6.96), (14, 30), (join_x, join_y)]
            ),
            s3d.arc(center=(0, end_y), r=boss_d / 2, start=theta, end=90),
        ]
    )
    body = s3d.extrude(name, half, t, both=True)
    s3d.join(body, s3d.transform(s3d.copy(body), mirror="x"))
    body = grip_windows(body, t)
    s3d.hole(body, hole_d, on=(0, end_y - 0.06))
    s3d.hole(body, 4, on=s3d.grid(2, 1, boss_d).move(y=-length / 2 + 4, z=t / 2), depth=t / 2 + 1)
    tool = s3d.at(s3d.box("heel_relief", w + 2, 8, t / 2), y=-length / 2 + 4, z=-t / 2)
    return s3d.cut(body, tool)


def grip_windows(body, t):
    upper = s3d.poly(
        [
            (-4.61, 5.98),
            (4.61, 5.98),
            s3d.arc(center=(4.61, 10.48), r=4.5, start=-90, end=4),
            s3d.spline([(9.1, 10.8), (8.8, 24), (6.86, 38.8)]),
            s3d.arc(center=(0, 38.05), r=6.905, start=6.24, end=173.76),
            s3d.spline([(-6.86, 38.8), (-8.8, 24), (-9.1, 10.8)]),
            s3d.arc(center=(-4.61, 10.48), r=4.5, start=176, end=270),
        ]
    )
    lower = s3d.poly(
        [
            (-4, -4.52),
            (4, -4.52),
            s3d.arc(center=(4, -9.02), r=4.5, start=90, end=-5),
            s3d.spline([(8.48, -9.41), (7.8, -18), (6.5, -26.2)]),
            s3d.arc(center=(0, -25.67), r=6.525, start=-4.66, end=-175.34),
            s3d.spline([(-6.5, -26.2), (-7.8, -18), (-8.48, -9.41)]),
            s3d.arc(center=(-4, -9.02), r=4.5, start=185, end=90),
        ]
    )
    s3d.pocket(body, upper)
    s3d.pocket(body, lower)
    return body
