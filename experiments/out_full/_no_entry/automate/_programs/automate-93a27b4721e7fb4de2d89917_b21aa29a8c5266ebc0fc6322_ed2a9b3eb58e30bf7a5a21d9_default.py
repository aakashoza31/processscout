import math
import sand3d as s3d


def adjustable_support_stand():
    base = base_body()
    sliding_carriage = carriage(base, "sliding_carriage", x=-44.49, y=54.05, z=2.99, rx=90)
    return s3d.assembly("adjustable_support_stand", base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-2, 110))
    return sliding_carriage


def base_body():
    base_truss_piece = base_truss("base_truss")
    s3d.transform(base_truss_piece, x=0.01, y=0.05, z=3.99, rx=0, ry=0, rz=0)
    return s3d.group("base", base_truss_piece)


def sliding_carriage_body(name):
    piece = part_b(f"{name}_piece")
    s3d.transform(piece, x=44.5, y=30.5, z=0, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def base_truss(name, w=95, d=140, t=8, rail=6, corner=3, web=3, lip=5, groove_top=1.5):
    low = -t / 2
    ledge = low + web
    side = stepped_rail(name, w, d, t, rail, web, lip, groove_top)
    frame = s3d.join(side, s3d.transform(s3d.copy(side), mirror="x"))
    end = s3d.at(s3d.extrude("end", s3d.rect(w, web), web), y=(d - web) / 2, z=low)
    s3d.join(frame, end, s3d.transform(s3d.copy(end), mirror="y"))
    span = w - 2 * corner
    run = d / 2 - corner
    brace = diagonal(span, run, web, low)
    other = s3d.transform(s3d.copy(brace), mirror="x")
    s3d.join(
        frame,
        brace,
        other,
        s3d.transform(s3d.copy(brace), mirror="y"),
        s3d.transform(s3d.copy(other), mirror="y"),
    )
    envelope = s3d.extrude("outline", s3d.rect(w, d, r=corner), t, both=True)
    return s3d.intersect(frame, envelope)


def stepped_rail(name, w, d, t, rail, web, lip, groove_top):
    low = -t / 2
    ledge = low + web
    profile = s3d.poly(
        [
            (w / 2 - rail, low),
            (w / 2, low),
            (w / 2, t / 2),
            (w / 2 - lip, t / 2),
            (w / 2 - lip, groove_top),
            (w / 2 - web, groove_top),
            (w / 2 - web, ledge),
            (w / 2 - rail, ledge),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)


def diagonal(span, run, web, low):
    length = math.hypot(span, run)
    angle = -math.degrees(math.atan2(span, run))
    return s3d.at(s3d.extrude("brace", s3d.rect(web, length), web), y=run / 2, z=low, rz=angle)


def part_b(name, w=89, d=28, h=61, rail=3, foot=2.5, boss_d=6, bore_d=2.5, pitch_x=58, pitch_z=49):
    bottom = -h / 2
    top = h / 2
    outer_w = w - 2 * foot + 1
    left = -w / 2 + foot + rail / 2
    right = -left
    low = bottom + foot + boss_d
    high = low + pitch_z
    cx = right - boss_d / 2 - pitch_x / 2
    cz = (low + high) / 2
    frame = s3d.at(
        s3d.extrude(name, s3d.rect(outer_w, h - foot, r=rail), rail, both=True),
        y=d / 2 - rail / 2,
        z=foot / 2,
        rx=90,
    )
    opening = s3d.at(
        s3d.extrude("opening", s3d.rect(outer_w - 2 * rail, h - foot - rail - boss_d), d, both=True),
        y=d / 2 - rail / 2,
        z=(bottom + foot + boss_d + top - rail) / 2,
        rx=90,
    )
    s3d.cut(frame, opening)
    braces = truss_diagonal((cx - pitch_x / 2, low), (cx + pitch_x / 2, high), rail, rail, d / 2 - rail / 2)
    other = truss_diagonal((cx - pitch_x / 2, high), (cx + pitch_x / 2, low), rail, rail, d / 2 - rail / 2)
    wing = truss_diagonal((left, cz), (cx - pitch_x / 2, high), rail, rail, d / 2 - rail / 2)
    wing2 = truss_diagonal((left, cz), (cx - pitch_x / 2, low), rail, rail, d / 2 - rail / 2)
    s3d.join(frame, braces, other, wing, wing2)
    mounts = s3d.grid(2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2 - rail / 2, cz), normal=(0, -1, 0)))
    disks = s3d.at(s3d.extrude("pads", s3d.circle(2 * boss_d), rail, both=True), on=mounts)
    s3d.join(frame, disks)
    clip = s3d.at(
        s3d.extrude("trim", s3d.rect(outer_w, h - foot, r=rail), d, both=True),
        y=0,
        z=foot / 2,
        rx=90,
    )
    s3d.intersect(frame, clip)
    pins = s3d.grid(2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2 - rail - foot, cz), normal=(0, -1, 0)))
    s3d.join(frame, s3d.at(s3d.extrude("boss", s3d.circle(boss_d), 2 * foot, both=True), on=pins))
    s3d.hole(
        frame,
        bore_d,
        on=s3d.grid(2, 2, pitch_x, pitch_z, on=s3d.Frame((cx, d / 2, cz), normal=(0, 1, 0))),
    )
    base = base_lattice(w, d, foot, rail, bottom)
    return s3d.join(frame, base)


def truss_diagonal(a, b, width, depth, y):
    dx, dz = b[0] - a[0], b[1] - a[1]
    return s3d.at(
        s3d.extrude("brace", s3d.rect(width, depth), math.hypot(dx, dz), both=True),
        x=(a[0] + b[0]) / 2,
        y=y,
        z=(a[1] + b[1]) / 2,
        ry=math.degrees(math.atan2(dx, dz)),
    )


def base_lattice(w, d, t, rail, z):
    base = s3d.at(s3d.extrude("foot", s3d.rect(w, d), t), z=z)
    s3d.pocket(base, s3d.rect(w - 8, d - 4), on=base.face("top"))
    upper = s3d.at(s3d.extrude("rim", s3d.rect(w - 4, d), t), z=z + t)
    s3d.pocket(upper, s3d.rect(w - 8, d - 7), on=upper.face("top").move(y=-rail / 2))
    length = math.hypot(w - 8, d - 7)
    diagonal = s3d.at(
        s3d.extrude("base cross", s3d.rect(length, rail), rail),
        y=-rail / 2,
        z=z,
        rz=math.degrees(math.atan2(d - 7, w - 8)),
    )
    twin = s3d.transform(s3d.copy(diagonal), mirror="x")
    return s3d.join(base, upper, diagonal, twin)
