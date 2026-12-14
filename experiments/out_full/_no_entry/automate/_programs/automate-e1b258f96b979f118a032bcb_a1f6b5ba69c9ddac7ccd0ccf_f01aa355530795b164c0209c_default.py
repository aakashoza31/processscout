import math
import sand3d as s3d


def slotted_link_mechanism():
    fixed_base = fixed_base_body()
    moving_link = slotted_linkage(fixed_base, "moving_link", x=-0.04, y=-0.04, z=10.04)
    return s3d.assembly("slotted_link_mechanism", fixed_base, moving_link)


def slotted_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_link = s3d.at(moving_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", moving_link, frame, kind="continuous")
    return moving_link


def fixed_base_body():
    right_drive_pin_piece = s3d.transform(rod("right_drive_pin_piece", d=10, length=30), x=49.96, y=-0.04, z=25.04)
    left_drive_pin_piece = s3d.transform(rod("left_drive_pin_piece", d=10, length=30), x=-50.04, y=-0.04, z=25.04)
    guide_plate_piece = s3d.transform(guide_plate("guide_plate_piece"), x=-0.04, y=-0.04, z=10.04)
    return s3d.group("fixed_base", right_drive_pin_piece, left_drive_pin_piece, guide_plate_piece)


def moving_link_body(name):
    moving_link_piece = s3d.transform(slotted_link(f"{name}_piece"), x=0, y=0, z=10)
    return s3d.group(name, moving_link_piece)


def rod(name, d=10, length=30):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def guide_plate(name, w=150, d=100, t=20, bore_d=10, groove_w=110, groove_d=80, groove_width=11):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = elliptical_channel(plate, groove_w, groove_d, groove_width, t / 2)
    s3d.hole(plate, bore_d, depth=t / 2, on=plate.face("top"))
    return plate


def elliptical_channel(plate, w, d, width, depth):
    outline = s3d.ellipse(w, d)
    outer = s3d.extrude("channel", outline, depth)
    inner = s3d.extrude("island", s3d.offset(outline, -width), depth)
    channel = s3d.cut(outer, inner)
    return s3d.cut(plate, channel)


def slotted_link(name, length=130, width=30, thickness=20, slot_d=10, slot_travel=16):
    plate_h = thickness / 2
    end_pitch = length - width
    plate = s3d.extrude(name, s3d.slot(length, width), plate_h)
    plate = link_slots(plate, slot_d, slot_travel, end_pitch - slot_travel)
    pin = s3d.at(s3d.cylinder("pin", slot_d, plate_h), z=-plate_h)
    return s3d.join(plate, pin)


def link_slots(plate, diameter, travel, pitch):
    return s3d.pocket(plate, s3d.slot(travel + diameter, diameter), on=s3d.grid(2, 1, pitch, on=plate.face("top")))
