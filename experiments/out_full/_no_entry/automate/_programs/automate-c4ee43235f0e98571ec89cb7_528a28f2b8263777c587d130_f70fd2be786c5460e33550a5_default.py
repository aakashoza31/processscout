import math
import sand3d as s3d


def part_a_assembly():
    part_a = part_a_body()
    part_a_b_body = spinning_body(part_a, "part_a_b_body")
    return s3d.assembly("part_a_assembly", part_a, part_a_b_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_b_body = s3d.at(part_a_b_body_body(name), on=frame)
    s3d.joint(f"{name}_spin", part_a_b_body, frame, kind="continuous")
    return part_a_b_body


def part_a_body():
    part_a_1 = part_a("part_a_1")
    part_a_1 = s3d.transform(part_a_1, x=0, y=0, z=13.5, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", part_a_1)


def part_a_b_body_body(name):
    part_a_b_body_piece = part_a(f"{name}_piece")
    part_a_b_body_piece = s3d.transform(part_a_b_body_piece, x=0, y=0, z=11.5, rx=180, ry=0, rz=90)
    return s3d.group(name, part_a_b_body_piece)


def part_a(
    name,
    width=59.57,
    length=139.57,
    height=23,
    bore=55.5,
    wall=0.535,
    floor=1,
    hub_d=16,
    hub_h=4,
    pin_d=2.7,
    pin_pitch=30.5,
    rail_width=8.56,
    rail_t=1.5,
):
    pitch = (length - width) / 2
    bottom = -height / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, pitch * 2), floor), z=bottom)
    disk = s3d.at(s3d.cylinder("end_floor", width, floor), y=pitch, z=bottom)
    s3d.join(base, disk, s3d.transform(s3d.copy(disk), mirror="y"))
    s3d.hole(base, bore, on=s3d.grid(1, 2, 0, pitch * 2))
    s3d.hole(base, width - 6, on=s3d.grid(2, 1, pitch * 2))
    half = end_wall(pitch, bore, wall, height, floor)
    side = s3d.extrude(
        "side_rib",
        s3d.stroke(s3d.arc(center=(pitch, 0), r=(width - 2) / 2, start=150, end=210), floor),
        hub_h,
    )
    side = s3d.at(side, z=bottom + floor)
    s3d.join(
        base,
        half,
        s3d.transform(s3d.copy(half), mirror="y"),
        side,
        s3d.transform(s3d.copy(side), mirror="x"),
    )
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_h), y=pitch, z=bottom)
    rail_length = pitch - hub_d / 2
    spoke = s3d.at(s3d.box("spoke", rail_width, rail_length, floor), y=(pitch + hub_d / 2) / 2, z=bottom)
    rails = s3d.at(
        s3d.box("rail", rail_t, rail_length, hub_h - floor),
        on=s3d.grid(2, 1, rail_width - rail_t),
        y=(pitch + hub_d / 2) / 2,
        z=bottom + floor,
    )
    s3d.join(hub, spoke, rails)
    s3d.join(base, hub, s3d.transform(s3d.copy(hub), mirror="y"))
    hub_bores(base, pitch, 4, 2.5, 6.4)
    hub_bores(base, -pitch, 4, 2.5, 6.4)
    s3d.hole(base, 15.41)
    pin = s3d.at(s3d.cylinder("pin", pin_d, 15), x=pin_pitch / 2, y=-pin_pitch / 2, z=bottom)
    s3d.join(base, pin, s3d.transform(s3d.copy(pin), rz=180))
    s3d.hole(base, 3, on=s3d.grid(2, 1, pin_pitch * 2**0.5, on=s3d.Frame().turn(rz=45)))
    return base


def hub_bores(ob, y, center_d, small_d, pitch):
    s3d.hole(ob, center_d, on=(0, y))
    s3d.hole(ob, small_d, on=s3d.grid(2, 2, pitch, pitch).move(y=y))


def end_wall(pitch, bore, wall, height, floor):
    rim = s3d.cylinder("rim", bore + 2 * wall, height - floor)
    s3d.hole(rim, bore)
    rim = s3d.at(rim, y=pitch, z=-height / 2 + floor)
    low = -height / 2 + 5
    top = height / 2
    curve = s3d.poly(
        [
            (-pitch, low),
            (pitch - 3, low),
            s3d.spline(
                [(pitch - 3, low), (pitch + 6, low + 3), (pitch + 20, top - 1), (pitch + 25, top)],
                tangents=((1, 0), (1, 0)),
            ),
            (pitch + bore, top),
            (pitch + bore, height),
            (-pitch, height),
        ]
    )
    tool = s3d.at(s3d.extrude("trim", curve, bore * 2, both=True), rx=90, rz=90)
    return s3d.cut(rim, tool)
