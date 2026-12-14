import math
import sand3d as s3d


def adjustable_linkage():
    part_d = part_d_body()
    left_link = linkage(part_d, "left_link", x=-7.63, y=-5.03, z=108.4, rx=90)
    right_link = linkage(part_d, "right_link", x=7.61, y=5.13, z=108.4, rx=90, rz=180)
    return s3d.assembly("adjustable_linkage", part_d, left_link, right_link)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link = s3d.at(link_body(name), on=frame)
    s3d.joint(f"{name}_spin", link, frame, kind="continuous")
    return link


def part_d_body():
    small_pivot_pin_piece = rod("part_d_body_small_pivot_pin", 4.57, 10.16)
    small_pivot_pin_piece = s3d.transform(small_pivot_pin_piece, x=-0.01, y=0.05, z=103.32)
    large_pivot_pin_1 = rod("part_d_body_large_pivot_pin_1", 5.84, 10.16)
    large_pivot_pin_1 = s3d.transform(large_pivot_pin_1, x=7.61, y=0.05, z=108.4)
    mounting_bracket_piece = mounting_bracket("part_d_body_mounting_bracket")
    mounting_bracket_piece = s3d.transform(mounting_bracket_piece, x=-0.01, y=0.05, z=154.68)
    large_pivot_pin_2 = rod("part_d_body_large_pivot_pin_2", 5.84, 10.16)
    large_pivot_pin_2 = s3d.transform(large_pivot_pin_2, x=-7.63, y=0.05, z=108.4)
    return s3d.group("part_d_body", small_pivot_pin_piece, large_pivot_pin_1, mounting_bracket_piece, large_pivot_pin_2)


def link_body(name):
    link_piece = slotted_link(f"{name}_piece")
    link_piece = s3d.transform(link_piece, x=0.2, y=-51.44, z=-5.08, rx=-90)
    return s3d.group(name, link_piece)


def slotted_link(name, w=11.43, d=10.16, h=113.4, radius=2.54, pitch=12.7, bore=7.62, web=3.81, gap=4.32, datum=-3.38):
    body = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    body = s3d.at(body, x=-0.2, z=0.2)
    body = channel(body, w, h, web, gap)
    body = face_slots(body, bore, pitch, d, datum)
    body = face_holes(body, bore, pitch, d, datum, radius)
    return body


def channel(body, w, h, web, gap):
    tool = s3d.extrude("channel", s3d.rect(2 * w, gap), h, both=True)
    tool = s3d.at(tool, x=-0.2 + w / 2 - web - w, z=0.2 + web)
    return s3d.cut(body, tool)


def face_slots(body, bore, pitch, d, datum):
    tool = s3d.extrude("slots", s3d.slot(pitch + bore, bore), d * 2, both=True)
    tool = s3d.at(tool, rz=90)
    frames = s3d.grid(1, 2, 0, 3 * pitch, on=s3d.Frame(origin=(-0.2, 0, datum), normal=(0, -1, 0)))
    return s3d.cut(body, s3d.at(tool, on=frames))


def face_holes(body, bore, pitch, d, datum, radius):
    frame = s3d.Frame(origin=(-0.2, -d / 2, datum), normal=(0, -1, 0))
    s3d.hole(body, bore, on=s3d.grid(1, 3, 0, 3 * pitch, on=frame))
    top = s3d.Frame(origin=(-0.2, -d / 2, datum + 4 * pitch + radius), normal=(0, -1, 0))
    s3d.hole(body, radius * 2.5, on=top)
    return body


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def mounting_bracket(
    name,
    width=30.48,
    thickness=3.81,
    height=111.61,
    pitch=28.575,
    crown_z=45.155,
    ear_z=-46.285,
    hole_z=19.44,
    slot_z=33.73,
    ear_angle=20,
):
    stem = width / 2
    half = stem / 2
    radius = stem * 2 / 3
    shift = radius - half
    crown_angle = math.degrees(math.acos(shift / radius))
    bottom = -height / 2
    ear_dx = half * math.cos(math.radians(ear_angle))
    ear_dz = half * math.sin(math.radians(ear_angle))
    outline = s3d.poly(
        [
            (-half + thickness / 2, bottom),
            (half - thickness / 2, bottom),
            s3d.arc(center=(half, bottom), r=thickness / 2, start=180, end=90),
            (half + ear_dx, ear_z - ear_dz),
            s3d.arc(center=(half, ear_z), r=half, start=-ear_angle, end=ear_angle),
            (half, ear_z + half + thickness / 2),
            s3d.arc(center=(half, ear_z + half + thickness / 2), r=thickness / 2, start=-90, end=-270),
            (half, crown_z),
            s3d.arc(center=(-shift, crown_z), r=radius, start=0, end=crown_angle),
            s3d.arc(center=(shift, crown_z), r=radius, start=180 - crown_angle, end=180),
            (-half, ear_z + half + thickness),
            s3d.arc(center=(-half, ear_z + half + thickness / 2), r=thickness / 2, start=90, end=-90),
            (-half - ear_dx, ear_z + ear_dz),
            s3d.arc(center=(-half, ear_z), r=half, start=180 - ear_angle, end=180 + ear_angle),
            (-half, bottom + thickness / 2),
            s3d.arc(center=(-half, bottom), r=thickness / 2, start=90, end=0),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return perforations(plate, thickness, stem, pitch, ear_z, hole_z, slot_z)


def perforations(plate, t, stem, pitch, ear_z, hole_z, slot_z):
    face = s3d.Frame((0, 0, hole_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(plate, t * 4 / 3, on=s3d.grid(1, 3, 0, pitch, on=face))
    ear_frame = s3d.Frame((0, 0, ear_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(plate, t * 5 / 3, on=s3d.grid(2, 1, stem, 0, on=ear_frame))
    s3d.hole(plate, t * 4 / 3, on=ear_frame.move(y=-t * 4 / 3))
    slot_frame = s3d.Frame((0, t / 2, slot_z - pitch), normal=(0, 1, 0), up=(0, 0, 1)).turn(rz=90)
    s3d.pocket(plate, s3d.slot(stem, stem / 2), depth=t, on=s3d.grid(3, 1, pitch, 0, on=slot_frame))
    return plate
