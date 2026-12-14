import math
import sand3d as s3d


def slotted_linkage():
    part_d = part_d_body()
    rotating_shaft = shaft(part_d, "rotating_shaft", x=-15, y=6.8, z=41.25, rx=90, ry=15.88)
    sliding_shaft = sliding_shaft_(part_d, "sliding_shaft", x=-33.3, y=-6.89, z=11.2, rx=90, ry=82.66)
    adjustable_pin = pin(part_d, "adjustable_pin", x=35.58, y=6.8, z=126.51, rx=-67.08, rz=-90)
    return s3d.assembly("slotted_linkage", part_d, rotating_shaft, sliding_shaft, adjustable_pin)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shaft = s3d.at(rotating_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shaft, frame, kind="continuous")
    return rotating_shaft


def sliding_shaft_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_shaft = s3d.at(sliding_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_shaft, frame, kind="prismatic", range=(-5, 5))
    return sliding_shaft


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    adjustable_pin = s3d.at(adjustable_pin_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", adjustable_pin, frame, kind="prismatic", range=(-118.7, 12.3))
    s3d.joint(f"{name}_spin", adjustable_pin, frame_2, kind="continuous")
    return adjustable_pin


def part_d_body():
    crank_link_piece = s3d.transform(crank_link("crank_link_piece"), x=-25.59, y=1.8, z=24.38, rx=-90, ry=82.66, rz=0)
    slotted_plate_piece = s3d.transform(
        slotted_plate("slotted_plate_piece"), x=36.1, y=5.05, z=107.76, rx=0, ry=-90, rz=90
    )
    return s3d.group("part_d_body", crank_link_piece, slotted_plate_piece)


def rotating_shaft_body(name):
    rotating_shaft_piece = s3d.transform(rod(f"{name}_piece", d=5, length=50))
    return s3d.group(name, rotating_shaft_piece)


def sliding_shaft_body(name):
    sliding_shaft_piece = s3d.transform(rod(f"{name}_piece", d=5, length=50))
    return s3d.group(name, sliding_shaft_piece)


def adjustable_pin_body(name):
    adjustable_pin_piece = s3d.transform(rod(f"{name}_piece", d=4, length=25), z=-12.5)
    return s3d.group(name, adjustable_pin_piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def crank_link(name, w=44.1, d=38.66, t=10, hole_d=5, end_d=20, small_d=13.34, inner_d=30.82, sweep_d=59.49):
    a = (-w / 2 + small_d / 2, -d / 2 + small_d / 2)
    b = (w / 2 - end_d / 2, d / 2 - end_d / 2)
    c = (b[0] - (end_d + inner_d) / 2, b[1])
    o = (-17.49, 10.32)
    theta = math.degrees(math.atan2(c[1] - a[1], c[0] - a[0]))
    phi = math.degrees(math.atan2(b[1] - o[1], b[0] - o[0])) - math.degrees(
        math.acos((sweep_d - end_d) / 2 / math.dist(o, b))
    )
    outline = s3d.poly(
        [
            s3d.arc(center=a, r=small_d / 2, start=theta, end=theta + 180),
            s3d.arc(center=o, r=sweep_d / 2, start=theta + 180, end=phi + 360),
            point_on_circle(b, end_d / 2, phi),
            s3d.arc(center=b, r=end_d / 2, start=phi, end=180),
            s3d.arc(center=c, r=inner_d / 2, start=0, end=theta - 180),
        ]
    )
    link = s3d.extrude(name, outline, t, both=True)
    return drill_ends(link, hole_d, a, b)


def point_on_circle(center, r, angle):
    return (center[0] + r * math.cos(math.radians(angle)), center[1] + r * math.sin(math.radians(angle)))


def drill_ends(link, diameter, a, b):
    return s3d.hole(link, diameter, on=[a, b])


def slotted_plate(name, w=53.89, d=23.14, t=3.5, end_l=-21.26, end_r=20.68, slot_d=4, slot_y=0.52):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    slot_length = end_r - end_l + slot_d
    slot_profile = s3d.at(s3d.slot(slot_length, slot_d), x=(end_l + end_r) / 2, y=slot_y)
    cutter = s3d.extrude("slot_tool", slot_profile, t + 2, both=True)
    s3d.cut(plate, cutter)
    return plate
