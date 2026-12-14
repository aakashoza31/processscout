import math
import sand3d as s3d


def adjustable_pipe_support():
    part_a = part_a_body()
    sliding_saddle = saddle(part_a, "sliding_saddle", x=-7.55, y=-16.98, z=19.33)
    return s3d.assembly("adjustable_pipe_support", part_a, sliding_saddle)


def saddle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_saddle = s3d.at(sliding_saddle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_saddle, frame, kind="prismatic", range=(0, 11.3))
    return sliding_saddle


def part_a_body():
    mounting_plate_piece = mounting_plate("part_a_body_piece")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=-0.05, y=0.02, z=14.75, rx=90)
    return s3d.group("part_a_body", mounting_plate_piece)


def sliding_saddle_body(name):
    pipe_saddle_piece = pipe_saddle(f"{name}_piece")
    pipe_saddle_piece = s3d.transform(pipe_saddle_piece, x=7.5, y=0, z=-15.3, rx=0, ry=0, rz=0)
    return s3d.group(name, pipe_saddle_piece)


def mounting_plate(
    name,
    w=28,
    t=9.05,
    h=42,
    end_w=22,
    corner=3,
    front=4,
    bore=9,
    screw=3.05,
    pitch=15,
    end_pitch=34,
    slot_d=3.2,
    slot_cb=5.9,
    slot_r=9,
    slot_length=5.2,
    relief_d=10,
    relief_span=25.66,
    notch_d=10.1,
    notch_y=-5.47,
    notch_length=10,
):
    outline = plate_outline(w, h, end_w, corner, relief_d)
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    plate = rear_relief(plate, t, front, relief_d, relief_span, w)
    s3d.hole(plate, bore, on=s3d.Frame((0, t / 2, 0), normal=(0, 1, 0)))
    s3d.hole(
        plate,
        screw,
        on=s3d.grid(2, 2, pitch, end_pitch, on=s3d.Frame((0, t / 2, 0), normal=(0, 1, 0))),
    )
    plate = radial_slots(plate, t, front, slot_d, slot_cb, slot_r, slot_length)
    notch = s3d.extrude("end relief", s3d.circle(notch_d), notch_length)
    notch = s3d.at(notch, y=notch_y, z=h / 2 - notch_length)
    plate = s3d.cut(plate, notch, s3d.transform(s3d.copy(notch), mirror="z"))
    return plate


def plate_outline(width, height, end_width, corner, radius):
    cx = end_width / 2 + radius
    cz = math.sqrt((width / 2 + radius) ** 2 - cx**2)
    angle = math.degrees(math.atan2(cz, cx))
    half = s3d.poly(
        [
            (0, height / 2),
            (end_width / 2 - corner, height / 2),
            s3d.arc(center=(end_width / 2 - corner, height / 2 - corner), r=corner, start=90, end=0),
            (end_width / 2, cz),
            s3d.arc(center=(cx, cz), r=radius, start=180, end=180 + angle),
            s3d.arc(center=(0, 0), r=width / 2, start=angle, end=-angle),
            s3d.arc(center=(cx, -cz), r=radius, start=180 - angle, end=180),
            (end_width / 2, -height / 2 + corner),
            s3d.arc(center=(end_width / 2 - corner, -height / 2 + corner), r=corner, start=0, end=-90),
            (0, -height / 2),
        ]
    )
    return s3d.mirror(half)


def rear_relief(plate, thickness, front, diameter, span, width):
    tool = s3d.extrude("rear pocket", s3d.slot(span, diameter), width, both=True)
    tool = s3d.at(tool, ry=90, y=thickness / 2 - front - diameter / 2)
    return s3d.cut(plate, tool)


def radial_slots(plate, thickness, front, diameter, counterbore, radius, length):
    frames = s3d.ring(4, radius, start=45, on=s3d.Frame((0, thickness / 2, 0), normal=(0, 1, 0)))
    plate = s3d.pocket(plate, s3d.slot(length, diameter), depth=thickness, on=frames)
    back_frames = s3d.ring(4, radius, start=45, on=s3d.Frame((0, thickness / 2 - front, 0), normal=(0, -1, 0)))
    return s3d.pocket(plate, s3d.slot(length + counterbore - diameter, counterbore), depth=1.6, on=back_frames)


def pipe_saddle(name, length=22, width=8, height=8.05, mount_d=3, cradle_d=10.1):
    body = s3d.extrude(name, s3d.rect(length, width, r=3), height, both=True)
    cradle = s3d.at(s3d.cylinder("cradle_tool", cradle_d, width), rx=90, y=width / 2, z=height / 2 + 1.005)
    body = s3d.cut(body, cradle)
    s3d.hole(body, mount_d, on=s3d.grid(2, 1, length - 7))
    return body
