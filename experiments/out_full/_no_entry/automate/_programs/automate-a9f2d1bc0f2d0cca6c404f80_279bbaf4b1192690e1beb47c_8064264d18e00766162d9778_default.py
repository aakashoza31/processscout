import math
import sand3d as s3d


def sliding_stencil_panels():
    fixed_panel = fixed_panel_body()
    sliding_panel = panel(fixed_panel, "sliding_panel", x=-107.11, y=10.46, z=161.91, rx=-90)
    return s3d.assembly("sliding_stencil_panels", fixed_panel, sliding_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_panel = s3d.at(sliding_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_panel, frame, kind="prismatic", range=(0, 17.7))
    return sliding_panel


def fixed_panel_body():
    perforated_stencil_1 = s3d.transform(
        perforated_stencil("perforated_stencil_1"), x=0.04, y=8.87, z=80.95, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_panel", perforated_stencil_1)


def sliding_panel_body(name):
    piece = s3d.transform(perforated_stencil(f"{name}_piece"), x=107.16, y=80.96, z=-19.24, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def perforated_stencil(name, w=233.36, t=3.18, h=161.93, pitch=30.16, row=25.4, bore=19.05, rail=6.35, slit=3.18):
    width = 7 * pitch + slit
    plate = s3d.extrude(name, s3d.rect(width, h), t, both=True)
    add_lobes(plate, width, t, row, w)
    top = h / 2 - row / 2
    s3d.hole(plate, bore, on=s3d.grid(7, 1, pitch).move(y=top))
    s3d.hole(plate, bore, on=s3d.grid(7, 1, pitch).move(y=top - 4 * row))
    for level in (1, 2, 3):
        s3d.hole(plate, bore, on=s3d.grid(2, 1, 6 * pitch).move(y=top - level * row))
    s3d.hole(plate, bore, on=s3d.grid(2, 1, 3 * pitch).move(x=pitch / 2, y=top - row))
    s3d.hole(plate, bore, on=(0, top - 3 * row))
    stencil_word(plate, "H", -2 * pitch, top - row, row, t)
    stencil_word(plate, "M", 0, top - row, row, t)
    stencil_word(plate, "E", pitch, top - row, row, t)
    for letter, x in zip("SWEET", (-2 * pitch, -pitch, 0, pitch, 2 * pitch)):
        stencil_word(plate, letter, x, top - 2 * row, row, t)
    stencil_word(plate, "H", -pitch, top - 3 * row, row, t)
    stencil_word(plate, "M", pitch, top - 3 * row, row, t)
    stencil_word(plate, "E", 2 * pitch, top - 3 * row, row, t)
    for letter, x in zip("EST219", (-3 * pitch, -2 * pitch, -pitch, 0, 2 * pitch, 3 * pitch)):
        stencil_word(plate, letter, x, top - 5 * row, row, t)
    slot_cut(plate, s3d.ellipse(rail * 2, bore), s3d.Frame((pitch, top - 5 * row, t)), t)
    slot_cut(
        plate,
        s3d.rect(rail, slit / 2),
        s3d.Frame((3 * pitch + rail / 2, top - 5 * row + slit, t)),
        t,
    )
    for level in (0, 3, 5):
        slot_cut(
            plate,
            s3d.rect(slit, row / 2),
            s3d.grid(6, 1, pitch).move(y=top - level * row - rail, z=t),
            t,
        )
    slot_cut(plate, s3d.rect(width - 2 * rail, slit), s3d.Frame((0, -h / 2 + rail + slit / 2, t)), t)
    for level in (0, 2, 4):
        slot_cut(
            plate,
            s3d.rect(slit, row / 2),
            s3d.grid(2, 1, width - rail).move(y=top - level * row - rail, z=t),
            t,
        )
    return s3d.at(plate, rx=90)


def add_lobes(plate, width, t, row, w):
    lobe = s3d.extrude("lobe", s3d.ellipse(w - width, row * 1.5), t, both=True)
    s3d.join(plate, s3d.at(lobe, on=s3d.grid(2, 2, width, row * 3)))


def stencil_word(plate, letter, x, y, size, t):
    tool = s3d.extrude("letter", s3d.text(letter, size), t * 2, both=True)
    s3d.cut(plate, s3d.at(tool, x=x, y=y))


def slot_cut(plate, profile, frames, t):
    s3d.pocket(plate, profile, on=frames, depth=2 * t)
