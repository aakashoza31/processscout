import math
import sand3d as s3d


def swivel_pipe_clamp():
    fixed_mount = fixed_mount_body()
    rotating_clamp = clamp(fixed_mount, "rotating_clamp", x=-5.81, y=-13.81, z=34.72)
    return s3d.assembly("swivel_pipe_clamp", fixed_mount, rotating_clamp)


def clamp(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_clamp = s3d.at(rotating_clamp_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_clamp, frame, kind="continuous")
    return rotating_clamp


def fixed_mount_body():
    mounting_bracket_piece = mounting_bracket("fixed_mount_piece")
    mounting_bracket_piece = s3d.transform(mounting_bracket_piece, x=-11.53, y=-23.25, z=25.02, rz=-26)
    return s3d.group("fixed_mount", mounting_bracket_piece)


def rotating_clamp_body(name):
    pipe_clamp_piece = pipe_clamp(f"{name}_piece")
    pipe_clamp_piece = s3d.transform(pipe_clamp_piece, x=12.02, y=30, z=-3.4, rz=-90)
    return s3d.group(name, pipe_clamp_piece)


def mounting_bracket(name, w=63, d=38, h=50, web_h=34, lug_pitch=13.6, lug_t=5.8, pin_d=6, screw_d=3.5):
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            s3d.arc(center=(-37, 11), r=30.5, start=-79.6, end=-49),
            s3d.arc(center=(-17, -2.25), r=10, start=-90, end=0),
            (-7, 1.5),
            s3d.arc(center=(-4.5, -2), r=4.5, start=147, end=90),
            (1, 2.5),
            s3d.arc(center=(1, 11), r=8.5, start=-90, end=20),
            (10.5, 15),
            (14.74, 12.61),
            s3d.arc(center=(9.74, 3.95), r=10, start=60, end=20),
            (29.46, -d / 2),
        ]
    )
    ob = s3d.extrude(name, outline, web_h, both=True)
    add_knuckles(ob, lug_pitch, lug_t, pin_d)
    add_mounts(ob, h, web_h, screw_d)
    return ob


def add_knuckles(ob, pitch, t, pin_d):
    ear = s3d.extrude("knuckle", s3d.circle(16), t, both=True)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(11, 8.5), t, both=True), x=-2.5, y=-4.25)
    s3d.join(ear, neck)
    s3d.hole(ear, pin_d)
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame(origin=(1, 11, 0), normal=(1, 0, 0), up=(0, 1, 0)))
    s3d.join(ob, s3d.at(ear, on=frames, ry=-90))


def add_mounts(ob, h, web_h, screw_d):
    tab_r = (h - web_h) / 4
    tab = s3d.extrude("mount", s3d.circle(tab_r * 2), 6)
    stem = s3d.at(s3d.extrude("stem", s3d.rect(tab_r * 2, tab_r), 6), y=tab_r / 2)
    s3d.join(tab, stem)
    s3d.hole(tab, screw_d)
    lower = s3d.at(tab, on=s3d.Frame(origin=(25.46, -19, -21), normal=(0, 1, 0)))
    other = s3d.transform(s3d.copy(lower), x=-40)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    s3d.join(ob, lower, other, upper)
    crest = s3d.poly(
        [
            (4, web_h / 2),
            (4, h / 2),
            (11.52, h / 2),
            (11.52, 22),
            s3d.arc(center=(16.52, 22), r=5, start=180, end=360),
            (21.46, 21),
            (25.46, 17),
        ]
    )
    crown = s3d.extrude("upper_land", crest, 6)
    s3d.join(ob, s3d.at(crown, rx=90, y=-13))
    back = s3d.poly(
        [
            (4, 17),
            (4, h / 2),
            (10.76, h / 2),
            (10.76, 22),
            s3d.arc(center=(15.76, 22), r=5, start=180, end=270),
        ]
    )
    s3d.join(ob, s3d.at(s3d.extrude("rear_land", back, 5), rx=90, y=-8.25))


def pipe_clamp(
    name,
    w=76,
    d=84.03,
    h=34,
    bore=46.5,
    outer=60,
    cx=-8,
    cy=-12.02,
    lug_top=28.44,
    slit=3,
    lug_w=8,
    ear_d=16,
    boss_d=11,
    boss_l=21.8,
):
    ear_x = w / 2 - ear_d / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(outer), h, both=True), x=cx, y=cy)
    jaws = s3d.at(
        s3d.extrude("jaw", s3d.rect(2 * lug_w + slit, lug_top - cy), h, both=True),
        x=cx,
        y=(lug_top + cy) / 2,
    )
    s3d.join(body, jaws)
    add_ears(body, ear_x, cy, ear_d, h)
    s3d.hole(body, bore, on=s3d.Frame((cx, cy, h / 2)))
    opening = s3d.at(s3d.extrude("split", s3d.rect(slit, lug_top - cy), h, both=True), x=cx, y=(lug_top + cy) / 2)
    s3d.cut(body, opening)
    boss_x = -0.8
    boss_y = d / 2 - boss_l * math.sqrt(3) / 4 - boss_d / 4
    bolt = s3d.extrude("boss", s3d.circle(boss_d), boss_l, both=True)
    bolt = s3d.at(bolt, x=boss_x, y=boss_y, rx=90, rz=30)
    s3d.join(body, bolt)
    s3d.hole(
        body,
        6.5,
        on=s3d.Frame(
            (boss_x - boss_l / 4, boss_y + boss_l * math.sqrt(3) / 4, 0),
            normal=(-0.5, math.sqrt(3) / 2, 0),
        ),
        depth=boss_l,
    )
    add_bolt_holes(body, cx, 22.44, 12.3, lug_w, slit)
    return body


def add_ears(body, x, y, diam, h):
    thick = h / 5
    profile = s3d.poly(
        [
            (x - diam, y - diam / 2),
            (x, y - diam / 2),
            s3d.arc(center=(x, y), r=diam / 2, start=-90, end=90),
            (x - diam, y + diam / 2),
        ]
    )
    ears = s3d.extrude("ear", profile, thick, both=True)
    ears = s3d.at(ears, on=s3d.grid(1, 3, 0, 2 * thick, on=s3d.Frame(normal=(0, -1, 0))), rx=-90)
    s3d.join(body, ears)
    s3d.hole(body, 6, on=s3d.Frame((x, y, h / 2)))


def add_bolt_holes(body, cx, y, r, lug_w, slit):
    frame = s3d.Frame((cx - lug_w - slit / 2, y, 0), normal=(-1, 0, 0))
    s3d.hole(body, 5.5, on=s3d.grid(1, 2, 0, 2 * r, on=frame), depth=2 * lug_w + slit)
