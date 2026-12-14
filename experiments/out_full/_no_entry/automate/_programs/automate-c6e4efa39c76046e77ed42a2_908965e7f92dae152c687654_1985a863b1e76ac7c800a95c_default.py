import math
import sand3d as s3d


def planetary_gearset():
    gear_carrier = gear_carrier_body()
    planet_gear = gear(gear_carrier, "planet_gear", x=21.87, y=-2.5, z=37.5, rx=-90)
    drive_shaft = spinning_shaft(gear_carrier, "drive_shaft", y=-2.5, z=37.5, rx=-90)
    sun_gear = spinning_gear(drive_shaft, "sun_gear", z=5, rx=180, rz=180)
    return s3d.assembly("planetary_gearset", gear_carrier, planet_gear, drive_shaft, sun_gear)


def gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    planet_gear = s3d.at(planet_gear_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", planet_gear, frame, kind="continuous")
    return planet_gear


def spinning_shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_shaft = s3d.at(drive_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", drive_shaft, frame, kind="continuous")
    return drive_shaft


def spinning_gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sun_gear = s3d.at(sun_gear_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", sun_gear, frame, kind="continuous")
    return sun_gear


def gear_carrier_body():
    plate_piece = s3d.transform(plate("plate_piece"), x=5.47, z=37.5)
    ring_gear_piece = s3d.transform(ring_gear("ring_gear_piece"), z=37.5)
    return s3d.group("gear_carrier", plate_piece, ring_gear_piece)


def planet_gear_body(name):
    planet_piece = s3d.transform(planet(f"{name}_piece"), x=-0.24, z=2.5, rx=90)
    return s3d.group(name, planet_piece)


def drive_shaft_body(name):
    drive_shaft_piece = s3d.transform(shaft(f"{name}_piece"), z=2.5, rx=90)
    return s3d.group(name, drive_shaft_piece)


def sun_gear_body(name):
    sun_gear_piece = s3d.transform(sun(f"{name}_piece"), z=2.5, rx=90)
    return s3d.group(name, sun_gear_piece)


def plate(name, d=15, pin_d=8, pin_len=10, bore_d=6, corner=5, pitch_radius=21.88):
    cx = -pitch_radius / 4
    left = cx - pitch_radius / 2
    right = cx + pitch_radius
    rise = pitch_radius * math.sqrt(3) / 2
    thickness = d - pin_len
    outline = s3d.poly(
        [
            s3d.arc(center=(right, 0), r=corner, start=-60, end=60),
            s3d.arc(center=(left, rise), r=corner, start=60, end=180),
            s3d.arc(center=(left, -rise), r=corner, start=180, end=300),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, thickness), rx=90, y=d / 2)
    add_pins(body, pin_d, pin_len, pitch_radius, cx, d / 2 - thickness)
    s3d.hole(body, bore_d, depth=thickness, on=s3d.Frame(origin=(cx, d / 2, 0), normal=(0, 1, 0)))
    return body


def add_pins(body, diameter, length, radius, cx, back):
    pins = s3d.at(s3d.cylinder("pin", diameter, length), on=s3d.ring(3, radius))
    pins = s3d.transform(pins, rx=90, x=cx, y=back)
    s3d.join(body, pins)


def planet(name, width=5, module=2.05, bore_d=8):
    gear = s3d.gear(name, 9, module, width, bore=bore_d)
    key = s3d.extrude("keyway", s3d.rect(bore_d / 4, bore_d / 2), width + 2, both=True)
    key = s3d.at(key, y=bore_d / 2, z=width / 2)
    s3d.cut(gear, key)
    gear = s3d.at(gear, rx=90, x=0.24, y=width / 2)
    return s3d.transform(gear, ry=20)


def shaft(name, large_d=8, large_l=10, small_d=6, small_l=5):
    large = s3d.at(s3d.extrude("large", s3d.circle(large_d), large_l, both=True), rx=90, y=-2.5)
    small = s3d.at(s3d.extrude("small", s3d.circle(small_d), small_l, both=True), rx=90, y=5)
    s3d.join(large, small)
    return large


def sun(name, width=5, module=2.03, bore=8, key_width=2, key_top=5, teeth=12):
    body = s3d.gear(name, teeth, module, width, bore=bore)
    body = keyway(body, key_width, key_top, width)
    body = s3d.transform(body, rz=180 / teeth)
    return s3d.transform(body, y=width / 2, rx=90)


def keyway(body, width, top, depth):
    return s3d.pocket(body, s3d.rect(width, top), depth=depth, on=s3d.Frame((0, top / 2, depth)))


def ring_gear(name, outer_d=75, width=5, teeth=30):
    root_d = outer_d - 12
    ring = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    s3d.hole(ring, root_d, depth=width)
    tooth = s3d.extrude("tooth", s3d.rect(6, 1.2), width, both=True)
    tooth = s3d.at(tooth, x=-1)
    copies = s3d.at(tooth, on=s3d.ring(teeth, root_d / 2 - 1))
    s3d.join(ring, copies)
    return s3d.at(ring, rx=90)
