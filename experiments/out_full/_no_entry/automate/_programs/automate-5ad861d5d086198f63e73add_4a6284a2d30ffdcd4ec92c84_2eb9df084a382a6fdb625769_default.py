import math
import sand3d as s3d


def adjustable_slotted_mount():
    fixed_guide = fixed_guide_body()
    slide_carriage = carriage(fixed_guide, "slide_carriage", x=-32.49, y=-32.5, z=2.02)
    return s3d.assembly("adjustable_slotted_mount", fixed_guide, slide_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(slide_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(0, 14))
    return slide


def fixed_guide_body():
    guide_plate_piece = s3d.transform(guide_plate("guide_plate"), x=0.01, z=19.02)
    return s3d.group("fixed_guide", guide_plate_piece)


def slide_carriage_body(name):
    slotted_plate_piece = s3d.transform(slotted_plate(f"{name}_piece"), x=32.5, y=32.5, z=8, rx=180)
    return s3d.group(name, slotted_plate_piece)


def guide_plate(name, width=80, depth=80, thickness=2, post_height=28, post_width=12):
    plate = s3d.extrude(name, s3d.rect(width, depth, r=5), thickness, both=True)
    plate = s3d.at(plate, z=-14)
    s3d.hole(plate, 10, on=s3d.ring(4, 30.52, start=45, angle=360))
    slot_tool = s3d.extrude("long_slots", s3d.slot(46, 10), thickness + 2, both=True)
    slot_tool = s3d.at(slot_tool, x=25, z=-14, rz=90)
    s3d.cut(plate, slot_tool, s3d.transform(s3d.copy(slot_tool), mirror="x"))
    opening = s3d.extrude("opening", s3d.rect(34, 18), thickness + 2, both=True)
    s3d.cut(plate, s3d.at(opening, z=-14))
    narrow = s3d.extrude("end_slots", s3d.rect(34, 4), thickness + 2, both=True)
    s3d.cut(plate, s3d.at(s3d.copy(narrow), y=30, z=-14), s3d.at(narrow, y=-30, z=-14))
    post = s3d.extrude("post", s3d.rect(post_width, post_width), post_height)
    s3d.hole(post, 3.3, depth=post_height, on=(0, 0))
    post = s3d.at(post, z=-13, y=16.75)
    s3d.join(plate, post, s3d.transform(s3d.copy(post), mirror="y"))
    return plate


def slotted_plate(name, w=80, d=80, h=20, thickness=2, post=8, post_pitch=15, bore=3.3, fixing=9.3, slot_width=10):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=slot_width / 2), thickness), z=-h / 2)
    s3d.hole(plate, fixing, on=s3d.grid(2, 2, w - post_pitch, d - post_pitch))
    plate = plate_openings(plate, w, d, h, thickness, post_pitch, slot_width)
    foot = s3d.extrude("post_foot", s3d.rect(post + 2 * thickness, post + 2 * thickness), thickness, taper=45)
    stem = s3d.at(s3d.extrude("post", s3d.rect(post, post), h - 2 * thickness), z=thickness)
    s3d.join(foot, stem)
    s3d.join(plate, s3d.at(foot, on=s3d.grid(2, 1, post_pitch), z=-h / 2 + thickness))
    s3d.hole(plate, bore, on=s3d.grid(2, 1, post_pitch))
    return plate


def plate_openings(plate, w, d, h, t, pitch, slot_width):
    slot_tool = s3d.extrude("side_slot", s3d.slot(d - 2 * pitch - slot_width / 2, slot_width), 2 * t, both=True)
    slot_tool = s3d.at(slot_tool, rz=90, z=-h / 2 + t / 2)
    s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(2, 1, w - 2 * pitch), z=-h / 2 + t / 2, rz=90))
    window = s3d.extrude("window", s3d.rect(pitch, pitch), 2 * t, both=True)
    s3d.cut(plate, s3d.at(window, on=s3d.grid(1, 2, 0, d / 2 - slot_width / 2 - t / 2 - t / 4), z=-h / 2 + t / 2))
    end_slot = s3d.extrude("end_slot", s3d.rect(w - 2 * pitch - slot_width - 3 * t, 2 * t), 2 * t, both=True)
    s3d.cut(plate, s3d.at(end_slot, on=s3d.grid(1, 2, 0, d - slot_width - 3 * t), z=-h / 2 + t / 2))
    return plate
