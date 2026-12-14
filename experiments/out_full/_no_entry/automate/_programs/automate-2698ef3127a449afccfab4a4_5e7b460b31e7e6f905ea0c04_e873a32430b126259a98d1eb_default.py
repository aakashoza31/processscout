import sand3d as s3d


def linear_slide():
    base = base_body()
    moving_rod = rod(base, "moving_rod", x=-20, z=3.6)
    return s3d.assembly("linear_slide", base, moving_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_rod = s3d.at(moving_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_rod, frame, kind="prismatic", range=(-3.6, 0))
    return moving_rod


def base_body():
    guide_block_piece = guide_block("guide_block_piece")
    s3d.transform(guide_block_piece, z=45)
    return s3d.group("base", guide_block_piece)


def moving_rod_body(name):
    piece = sliding_rod(f"{name}_piece")
    s3d.transform(piece, z=50)
    return s3d.group(name, piece)


def guide_block(
    name,
    w=120,
    d=25,
    h=90,
    wall=3,
    boss_d=20,
    boss_h=10,
    bore_d=9,
    pitch=40,
    pin_d=6,
    pin_h=9,
    slot_w=16,
    web=2,
    tooth_pitch=8,
    tooth_run=5,
):
    top = h / 2 - boss_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), h - boss_h, both=True), z=-boss_h / 2)
    s3d.pocket(
        body,
        s3d.rect(w - 2 * wall, d - 2 * wall),
        depth=h - boss_h - wall,
        on=s3d.Frame((0, 0, top)),
    )
    add_shelves(body, w, d, wall, slot_w, top)
    add_guides(body, d - 2 * wall, slot_w, web, top, tooth_pitch, tooth_run, boss_d)
    bosses = s3d.at(s3d.cylinder("boss", boss_d, boss_h), on=s3d.grid(2, 1, pitch), z=top)
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_h), on=s3d.grid(2, 1, w - boss_h), z=top)
    s3d.join(body, bosses, pins)
    s3d.hole(
        body,
        bore_d,
        depth=boss_h + wall,
        cbore=(bore_d + 2 * web, web),
        on=s3d.grid(2, 1, pitch).move(z=h / 2),
    )
    return body


def add_shelves(body, w, d, wall, slot_w, top):
    width = (w - 2 * wall - slot_w) / 2
    shelf = s3d.at(s3d.box("shelf", width, d - 2 * wall, wall), x=slot_w / 2 + width / 2, z=top - wall)
    s3d.join(body, shelf, s3d.transform(s3d.copy(shelf), mirror="x"))


def add_guides(body, depth, slot_w, web, top, pitch, run, upper_length):
    upper_bottom = top - upper_length
    profile = s3d.poly(
        [
            (slot_w / 2, top),
            (slot_w / 2 + web, top),
            (slot_w / 2 + web, upper_bottom),
            (run, upper_bottom - pitch),
            (run, upper_bottom - pitch + web),
            (slot_w / 2, upper_bottom),
        ]
    )
    upper = s3d.at(s3d.extrude("upper guide", profile, depth, both=True), rx=90)
    tooth_profile = s3d.poly(
        [
            (slot_w / 2 + web, upper_bottom - web),
            (slot_w / 2 + web, upper_bottom - pitch / 2),
            (run, upper_bottom - pitch - pitch / 2),
            (run, upper_bottom - pitch - web),
        ]
    )
    tooth = s3d.extrude("guide tooth", tooth_profile, depth, both=True)
    frames = s3d.grid(1, 6, 0, pitch, on=s3d.Frame((0, 0, -pitch * 5 / 2), normal=(0, -1, 0), up=(0, 0, 1)))
    teeth = s3d.at(tooth, on=frames)
    half = s3d.join(upper, teeth)
    s3d.join(body, half, s3d.transform(s3d.copy(half), mirror="x"))


def sliding_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 100.0, both=True))
