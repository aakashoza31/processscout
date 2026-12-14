import sand3d as s3d
import math


def air_vent():
    vent_face = vent_face_body()
    sliding_mount = vent_mount(vent_face, "sliding_mount", x=-20.03, y=4.85, z=19.98)
    return s3d.assembly("air_vent", vent_face, sliding_mount)


def vent_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_mount = s3d.at(sliding_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_mount, frame, kind="prismatic", range=(0, 3))
    return sliding_mount


def vent_face_body():
    vent_grille_piece = s3d.transform(vent_grille("vent_grille_piece"), x=-0.03, y=2.35, z=21.48, rx=0, ry=0, rz=0)
    grille_bezel_piece = s3d.transform(
        grille_bezel("grille_bezel_piece"), x=-0.03, y=-1.35, z=21.48, rx=0, ry=0, rz=180
    )
    return s3d.group("vent_face", vent_grille_piece, grille_bezel_piece)


def sliding_mount_body(name):
    piece = s3d.transform(mounting_bracket(f"{name}_piece"), x=20, y=-4.8, z=-1, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def mounting_bracket(name, w=44, d=13.6, h=38, wall=2, lip=1.2, rear_return=7, front_return=3.2, tab_width=8, rise=8):
    floor_profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (tab_width / 2, d / 2),
            (tab_width / 2, d / 2 - wall),
            (-tab_width / 2, d / 2 - wall),
            (-tab_width / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    bracket = s3d.at(s3d.extrude(name, floor_profile, wall), z=-h / 2)
    rail = upright("upright", w, d, h, wall, lip, rear_return, front_return)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    back = s3d.at(s3d.box("back", w, lip, rise), y=-d / 2 + lip / 2, z=-h / 2)
    tabs = retaining_tabs(tab_width, wall, rise, d, h)
    return s3d.join(bracket, rail, twin, back, tabs)


def upright(name, w, d, h, wall, lip, rear_return, front_return):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + rear_return, -d / 2),
            (-w / 2 + rear_return, -d / 2 + lip),
            (-w / 2 + wall, -d / 2 + lip),
            (-w / 2 + wall, d / 2 - wall),
            (-w / 2 + front_return, d / 2 - wall),
            (-w / 2 + front_return, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.extrude(name, profile, h, both=True)


def retaining_tabs(width, wall, rise, d, h):
    tab = s3d.box("tab", width, wall, rise)
    return s3d.at(tab, on=s3d.grid(2, 1, 2 * width), y=d / 2 - wall / 2, z=-h / 2)


def vent_grille(
    name,
    w=39,
    h=39,
    t=4,
    corner_r=4,
    hole_d=2.6,
    boss_d=4,
    mounting_pitch=31,
    slot_length=26,
    slot_width=2,
    slot_pitch=4,
    slot_count=7,
    opening_width=14,
    opening_bottom=14.2,
    opening_top=17.5,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=corner_r), t / 2), z=-t / 2)
    plate = add_bosses(plate, boss_d, t / 2, mounting_pitch)
    plate = cut_vents(plate, slot_count, slot_pitch, slot_length, slot_width)
    plate = cut_opening(plate, opening_width, opening_top - opening_bottom, (opening_top + opening_bottom) / 2)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, mounting_pitch, mounting_pitch))
    return s3d.at(plate, rx=90, y=t / 2, z=0)


def add_bosses(plate, diameter, depth, pitch):
    bosses = s3d.at(s3d.cylinder("mounting_boss", diameter, depth), on=s3d.grid(2, 2, pitch, pitch))
    return s3d.join(plate, bosses)


def cut_vents(plate, count, pitch, length, width):
    frames = s3d.grid(count, 1, pitch)
    tool = s3d.at(s3d.extrude("vent", s3d.slot(length, width), width * 2, both=True), rz=90)
    return s3d.cut(plate, s3d.at(tool, on=frames))


def cut_opening(plate, width, height, centre):
    return s3d.pocket(plate, s3d.rect(width, height), on=s3d.Frame((0, centre, 0)))


def grille_bezel(
    name,
    w=39,
    depth=7.4,
    h=39,
    corner=4,
    wall=1.2,
    front=2,
    opening=23.4,
    opening_r=2.7,
    opening_z=1,
    boss_d=4,
    bore_d=1.75,
    boss_length=2,
):
    bezel = s3d.extrude(name, s3d.rect(w, h, r=corner), depth, both=True)
    bezel = s3d.at(bezel, rx=90)
    rear = s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0))
    s3d.pocket(bezel, s3d.rect(w - 2 * wall, h - 2 * wall, r=corner - wall), depth=depth - front, on=rear)
    face = s3d.Frame((0, depth / 2, opening_z), normal=(0, 1, 0))
    s3d.pocket(bezel, s3d.rect(opening, opening, r=opening_r), depth=front, on=face)
    grille_bezel_add_bosses(bezel, w - 2 * corner, h - 2 * corner, depth / 2 - front, boss_d, bore_d, boss_length)
    return bezel


def grille_bezel_add_bosses(bezel, px, pz, front_back, diameter, bore, length):
    frame = s3d.Frame((0, front_back, 0), normal=(0, -1, 0))
    mounts = s3d.grid(2, 2, px, pz, on=frame)
    boss = s3d.at(s3d.cylinder("mount", diameter, length), on=mounts)
    s3d.join(bezel, boss)
    s3d.hole(
        bezel,
        bore,
        depth=length + 1,
        on=s3d.grid(2, 2, px, pz, on=s3d.Frame((0, front_back - length, 0), normal=(0, -1, 0))),
    )
