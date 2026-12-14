import math
import sand3d as s3d


def sliding_vent_grille():
    part_a = part_a_body()
    sliding_carriage = grille(part_a, "sliding_carriage", x=-5.5, y=2.13, z=106.55, rx=-90, ry=0.65, rz=-90)
    return s3d.assembly("sliding_vent_grille", part_a, sliding_carriage)


def grille(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-119.1, 108))
    return sliding_carriage


def part_a_body():
    part_a_piece = part_a("part_a")
    end_cover_piece = s3d.transform(end_cover("end_cover"), x=-173.67, y=6.56, z=74.85, rx=0.65)
    fixed_grille_piece = s3d.transform(fixed_grille("fixed_grille"), y=1.6, z=74.79, rx=-0.65, rz=180)
    part_a_piece = s3d.transform(part_a_piece, y=-10.71, z=74.65, rx=0.65)
    return s3d.group("part_a_body", part_a_piece, end_cover_piece, fixed_grille_piece)


def sliding_carriage_body(name):
    sliding_carriage_piece = s3d.transform(sliding_grille(f"{name}_piece"), x=-4, y=31.5, z=11.07, ry=90, rz=-90)
    return s3d.group(name, sliding_carriage_piece)


def part_a(name, w=396.88, t=12.7, h=149.23, fin_pitch=11.1125, fin_thickness=2.54, fin_angle=25):
    frame = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    frame = round_border(frame, w, h, t)
    s3d.pocket(frame, s3d.rect(w - 4 * t, h - 4 * t), on=frame.face("top"))
    fin_h = 6 * t
    top = h / 2 - 2 * t
    web = s3d.extrude("web", s3d.poly([(-t / 2, -t / 2), (t / 2, -t / 2), (0, t / 2)]), fin_h)
    s3d.join(frame, s3d.at(web, rx=90, y=top))
    frame = add_slats(frame, w / 2 - 2 * t - 4 * fin_pitch, top, fin_h, t, fin_thickness, fin_pitch, fin_angle)
    return s3d.transform(s3d.at(frame, rx=90), mirror="y")


def add_slats(ob, center, top, length, depth, thickness, pitch, angle):
    lean = depth / 2 * math.tan(math.radians(angle))
    half_width = thickness / 2 / math.cos(math.radians(angle))
    profile = s3d.poly(
        [
            (-half_width - lean, -depth / 2),
            (half_width - lean, -depth / 2),
            (half_width + lean, depth / 2),
            (-half_width + lean, depth / 2),
        ]
    )
    fin = s3d.at(s3d.extrude("slat", profile, length), rx=90)
    fins = s3d.at(fin, on=s3d.grid(7, 1, pitch).move(x=-center, y=top))
    half = s3d.join(fins[0], fins[1:])
    return s3d.join(ob, half, s3d.transform(s3d.copy(half), mirror="x"))


def round_border(ob, w, h, t):
    profile = s3d.poly(
        [(w / 2 - t, -t / 2), s3d.arc(center=(w / 2 - t, t / 2), r=t, start=270, end=360), (w / 2, -t / 2)]
    )
    tool = s3d.at(s3d.extrude("edge_round", profile, h, both=True), rx=90)
    s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="x"))
    profile = s3d.poly(
        [(h / 2 - t, -t / 2), s3d.arc(center=(h / 2 - t, t / 2), r=t, start=270, end=360), (h / 2, -t / 2)]
    )
    tool = s3d.at(s3d.extrude("edge_round", profile, w, both=True), rx=90, rz=90)
    return s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="y"))


def end_cover(name):
    return s3d.extrude(name, s3d.rect(1.27, 21.84), 63.5, both=True)


def fixed_grille(name, w=177.8, t=1.78, h=63.5):
    pitch = 13.8
    count = 11
    slot_w = pitch / 2
    slot_h = h - pitch / 2
    first = -w / 2 + 33.63
    centers = s3d.grid(count, 1, pitch).move(x=first + (count - 1) * pitch / 2)
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    openings = s3d.at(s3d.extrude("slot", s3d.rect(slot_w, slot_h), t * 2, both=True), on=centers)
    s3d.cut(plate, openings)
    return s3d.at(plate, rx=90)


def sliding_grille(
    name,
    w=169.76,
    t=8,
    h=62.99,
    panel_w=147.62,
    skin=1.27,
    lip=0.51,
    rail=3.555,
    slot_w=5.72,
    pitch=13.85,
    tab_h=7.62,
    tab_top=27.09,
    finger_w=4.57,
    finger_pitch=11.1,
):
    panel_x = (w - panel_w) / 2
    front = t / 2
    back = front - lip - skin
    panel = s3d.at(s3d.extrude(name, s3d.rect(panel_w, h), skin, both=True), rx=90, x=panel_x, y=back + skin / 2)
    grille_openings(panel, slot_w, h - 2 * rail, pitch, -54.11 + slot_w / 2, front)
    edge = s3d.at(
        s3d.extrude("edge", s3d.rect(panel_w, rail), lip, both=True),
        rx=90,
        x=panel_x,
        y=front - lip / 2,
        z=(h - rail) / 2,
    )
    lower = s3d.transform(s3d.copy(edge), mirror="z")
    s3d.join(panel, edge, lower)
    tab_w = w - panel_w
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(tab_w, tab_h), skin + lip, both=True),
        rx=90,
        x=-w / 2 + tab_w / 2,
        y=(back + front) / 2,
        z=tab_top - tab_h / 2,
    )
    s3d.join(panel, tab)
    latch_fingers(panel, finger_w, finger_pitch, -w / 2 + tab_w / 2, back, -t / 2, tab_top - tab_h, tab_h)
    return panel


def grille_openings(panel, width, height, pitch, first, front):
    frame = s3d.Frame((first + pitch * 9 / 2, front, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(panel, s3d.rect(width, height), on=s3d.grid(10, 1, pitch, on=frame))


def latch_fingers(panel, width, pitch, x, back, tip, z, height):
    radius = width / 2
    outline = s3d.poly(
        [
            (-radius, back),
            (-radius, tip + radius),
            s3d.arc(center=(0, tip + radius), r=radius, start=180, end=360),
            (radius, back),
        ]
    )
    finger = s3d.at(s3d.extrude("finger", outline, height), z=z)
    fingers = s3d.at(finger, on=s3d.grid(2, 1, pitch, on=s3d.Frame((x, 0, 0))))
    return s3d.join(panel, fingers)
