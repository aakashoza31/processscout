import math
import sand3d as s3d


def wall_mounted_sensor_holder():
    wall_support = wall_support_body()
    pin_carriage = pin_slider(wall_support, "pin_carriage", x=-24.96, y=-50.04, z=100.03)
    holder_carriage = sensor_mount(pin_carriage, "holder_carriage", x=60, y=50, z=53.67)
    return s3d.assembly("wall_mounted_sensor_holder", wall_support, pin_carriage, holder_carriage)


def pin_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carriage = s3d.at(pin_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin_carriage, frame, kind="prismatic", range=(-53.7, 0))
    return pin_carriage


def sensor_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    holder_carriage = s3d.at(holder_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", holder_carriage, frame, kind="prismatic", range=(-37.2, 130.8))
    s3d.joint(f"{name}_spin", holder_carriage, frame, kind="continuous")
    return holder_carriage


def wall_support_body():
    wall_plate_piece = wall_plate("wall_plate_piece")
    wall_plate_piece = s3d.transform(wall_plate_piece, x=-37.46, y=-0.04, z=100.03, rx=0, ry=0, rz=0)
    return s3d.group("wall_support", wall_plate_piece)


def pin_carriage_body(name):
    piece = guide_pin(f"{name}_piece")
    piece = s3d.transform(piece, x=60, y=50, z=53.67, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def holder_carriage_body(name):
    sensor = sensor_holder(f"{name}_sensor_holder")
    sensor = s3d.transform(sensor, x=-0.34, y=-15.49, z=-46.82, rx=0, ry=0, rz=-1.27)
    magnet_piece = magnet(f"{name}_magnet")
    magnet_piece = s3d.transform(magnet_piece, x=-7.37, y=-26.83, z=-46.82, rx=90, ry=0, rz=-1.27)
    return s3d.group(name, sensor, magnet_piece)


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 200.0, both=True))


def sensor_holder(
    name,
    width=30,
    depth=10,
    height=32,
    bore_d=30.4,
    axis_y=15.49,
    corner=4,
    slot_outer=38,
    slot_inner=34,
    slot_length=7,
    pitch=13,
):
    outline = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, depth / 2 - corner),
            (width / 2 - corner, depth / 2),
            (-width / 2 + corner, depth / 2),
            (-width / 2, depth / 2 - corner),
        ]
    )
    holder = s3d.extrude(name, outline, height, both=True)
    holder = curved_bore(holder, bore_d, axis_y, height)
    holder = annular_slots(holder, slot_outer, slot_inner, slot_length, pitch, axis_y)
    return holder


def curved_bore(holder, diameter, axis_y, height):
    return s3d.hole(holder, diameter, on=s3d.local(holder, 0, axis_y, height / 2))


def annular_slots(holder, outer, inner, length, pitch, axis_y):
    tool = s3d.extrude("annular_slot", s3d.circle(outer), length, both=True)
    tool = s3d.hole(tool, inner)
    tool = s3d.transform(tool, y=axis_y, z=pitch / 2)
    other = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(holder, tool, other)


def magnet(name, width=16.5, depth=32, height=13, radius=10):
    r = depth / 2
    back = width - r
    cx = -width / 2 + back
    bottom = -height / 2
    shoulder = height / 2 - radius
    profile = s3d.poly(
        [
            (0, bottom),
            (r, bottom),
            (r, shoulder),
            s3d.arc(center=(r - radius, shoulder), r=radius, start=0, end=90),
            (0, height / 2),
        ]
    )
    cap = s3d.at(s3d.revolve(name, profile), x=cx)
    cap = s3d.split(cap, s3d.Frame((cx, 0, 0), normal=(1, 0, 0)), keep="above")
    section = s3d.poly(
        [
            (-r, bottom),
            (r, bottom),
            (r, shoulder),
            s3d.arc(center=(r - radius, shoulder), r=radius, start=0, end=90),
            (-r + radius, height / 2),
            s3d.arc(center=(-r + radius, shoulder), r=radius, start=90, end=180),
        ]
    )
    slab = s3d.extrude("back", section, back)
    slab = s3d.transform(slab, x=-width / 2, rx=90, rz=90)
    return s3d.join(cap, slab)


def wall_plate(name):
    return s3d.extrude(name, s3d.rect(25.0, 100.0), 200.0, both=True)
