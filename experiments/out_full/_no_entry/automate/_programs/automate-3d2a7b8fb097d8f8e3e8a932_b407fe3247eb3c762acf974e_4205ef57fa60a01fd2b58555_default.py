import sand3d as s3d
import math


def bed():
    mattress_carrier = mattress_carrier_body()
    frame_carriage = carriage(mattress_carrier, "frame_carriage", x=-47.64, y=32.99, z=44.42)
    return s3d.assembly("bed", mattress_carrier, frame_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_carriage = s3d.at(frame_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", frame_carriage, frame, kind="prismatic", range=(-5.1, 5.1))
    return frame_carriage


def mattress_carrier_body():
    mattress_piece = s3d.transform(mattress("mattress"), x=-0.02, y=1.24, z=22.83)
    return s3d.group("mattress_carrier", mattress_piece)


def frame_carriage_body(name):
    frame_carriage_piece = s3d.transform(part_b(f"{name}_piece"), x=47.63, y=-33.02, z=-19.05)
    return s3d.group(name, frame_carriage_piece)


def mattress(name):
    return s3d.extrude(name, s3d.rect(95.25, 63.5), 31.75, both=True)


def part_b(name, w=120.65, d=91.44, h=50.8, t=6.35, corner_r=5.08, pin_d=6.57, bore_d=6.73):
    pitch_x = w - 2 * t
    pitch_y = d - 2 * t
    plate = s3d.at(s3d.extrude(name, s3d.rect(pitch_x, pitch_y), t), z=-h / 2)
    slots(plate, w - 7 * t, t, 2 * t, 5)
    upright = corner_post(t, corner_r, h - t)
    upright = s3d.at(upright, x=pitch_x / 2, y=pitch_y / 2, z=-h / 2)
    other = s3d.transform(s3d.copy(upright), mirror="x")
    pair = s3d.join(upright, other)
    opposite = s3d.transform(s3d.copy(pair), mirror="y")
    s3d.join(plate, pair, opposite)
    frames = s3d.grid(2, 2, pitch_x, pitch_y)
    pins = s3d.at(s3d.cylinder("pin", pin_d, t), on=frames, z=h / 2 - t)
    s3d.join(plate, pins)
    bottom_bores(plate, bore_d, t * 1.2, pitch_x, pitch_y, -h / 2)
    return plate


def slots(ob, length, width, pitch, count):
    return s3d.pocket(ob, s3d.rect(length, width), on=s3d.grid(1, count, 0, pitch, on=ob.face("top")))


def corner_post(half_width, radius, height):
    a = half_width
    c = a - radius
    outline = s3d.poly(
        [
            (-a, -a),
            (a - radius, -a),
            s3d.arc(center=(c, -c), r=radius, start=270, end=360),
            (a, c),
            s3d.arc(center=(c, c), r=radius, start=0, end=90),
            (-c, a),
            s3d.arc(center=(-c, c), r=radius, start=90, end=180),
            (-a, -a),
        ]
    )
    return s3d.extrude("post", outline, height)


def bottom_bores(ob, diameter, depth, px, py, bottom):
    frame = s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, px, py, on=frame))
