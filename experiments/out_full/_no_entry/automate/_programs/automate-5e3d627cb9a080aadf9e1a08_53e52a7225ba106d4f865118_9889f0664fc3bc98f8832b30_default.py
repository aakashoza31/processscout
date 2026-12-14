import math
import sand3d as s3d


def slider_crank_linkage():
    fixed_support = fixed_support_body()
    part_a_body = slider_guide(fixed_support, "part_a_body", x=-52.6, y=3.13, z=244.79)
    crank_carrier = carrier(part_a_body, "crank_carrier", x=-15.88, y=-34.93, z=-101.6, rx=90)
    drive_link = link(crank_carrier, "drive_link", x=152.4, z=19.05, rz=88.55)
    follower_link = link(crank_carrier, "follower_link", x=76.2, z=19.05, piece_rz=-53.13, piece_x=-38.1, piece_y=50.8)
    pin_carrier = spinning_carrier(follower_link, "pin_carrier", x=-76.2, y=101.6, rx=180, rz=-53.13)
    return s3d.assembly(
        "slider_crank_linkage", fixed_support, part_a_body, crank_carrier, drive_link, follower_link, pin_carrier
    )


def slider_guide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(
        part_a_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", part_a_body, frame, kind="prismatic", range=(-33, 33))
    return part_a_body


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carrier_body = s3d.at(crank_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", carrier_body, frame, kind="continuous")
    return carrier_body


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-63.5, piece_y=0, piece_rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body_ob = s3d.at(link_body(name, x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", link_body_ob, frame, kind="continuous")
    return link_body_ob


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carrier = s3d.at(pin_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", pin_carrier, frame, kind="continuous")
    return pin_carrier


def fixed_support_body():
    piece = slider_block("slider_block")
    piece = s3d.transform(piece, x=-68.48, y=19, z=244.79)
    return s3d.group("fixed_support", piece)


def part_a_body_fn(name):
    piece = part_a(f"{name}_piece")
    piece = s3d.transform(piece, x=-15.88, y=6.35, z=0)
    return s3d.group(name, piece)


def crank_carrier_body(name):
    piece = crank(f"{name}_piece")
    piece = s3d.transform(piece, x=76.2, rx=-90)
    return s3d.group(name, piece)


def link_body(name, x=-63.5, y=0, rz=0):
    piece = connecting_rod(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=-9.53, rx=90, rz=rz)
    return s3d.group(name, piece)


def pin_carrier_body(name):
    piece = pivot_pin(f"{name}_piece")
    piece = s3d.transform(piece, z=42.86, rx=90)
    return s3d.group(name, piece)


def slider_block(name):
    return s3d.extrude(name, s3d.rect(31.75, 31.75), 31.75, both=True)


def connecting_rod(name, length=158.75, thickness=19.05, height=31.75, bore_d=19.05):
    profile = s3d.slot(length, height)
    rod = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(rod, bore_d, on=s3d.grid(2, 1, length - height, 0).turn(rx=90))
    return rod


def part_a(name, w=63.5, d=82.55, h=330.2, slot_w=25.4, groove_w=31.75, channel_floor=-76.2, cap=12.7, pin_d=19.05):
    depth = d - pin_d
    center_y = pin_d / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, depth), h, both=True), y=center_y)
    body = channel(body, slot_w, depth, h / 2 - cap - channel_floor, center_y, channel_floor)
    body = channel(body, groove_w, groove_w, h / 2 - channel_floor, center_y, channel_floor)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_d), rx=90, y=-depth / 2 + center_y, z=channel_floor - slot_w)
    return s3d.join(body, pin)


def channel(body, width, depth, height, y, floor):
    tool = s3d.at(s3d.extrude("channel", s3d.rect(width, depth), height), y=y, z=floor)
    return s3d.cut(body, tool)


def crank(name, length=184.15, depth=38.1, thickness=31.75, pin_d=19.05):
    web_depth = depth / 2
    pitch = (length - thickness) / 2
    web = s3d.extrude(name, s3d.slot(length, thickness), web_depth, both=True)
    web = s3d.at(web, rx=90, y=web_depth / 2)
    web = end_bore(web, pin_d, pitch)
    pins = rear_pins(pin_d, web_depth, pitch)
    return s3d.join(web, pins)


def end_bore(part, diameter, offset):
    return s3d.hole(part, diameter, on=s3d.bbox(part, "+Y").move(x=offset))


def rear_pins(diameter, length, pitch):
    pin = s3d.extrude("pin", s3d.circle(diameter), length, both=True)
    frames = s3d.grid(2, 1, pitch)
    pins = s3d.at(pin, on=frames, rx=90, y=-length / 2)
    return s3d.transform(pins, x=pitch / 2)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(19.05), 85.73, both=True), rx=90)
