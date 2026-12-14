import math

import sand3d as s3d


def part_g_alone():
    b0 = part_g_body()
    return s3d.assembly("part_g_alone", b0)


def part_g_body():
    return s3d.group(
        "part_g_body",
        s3d.transform(part_g("part_g"), x=0, y=0, z=12.15, rx=0, ry=0, rz=0),
    )


def part_g(
    name,
    w=188.46,
    d=188.46,
    t=24.3,
    radius=107,
    bore=28.05,
    tray_w=47,
    tray_d=61,
    wall=4,
    floor=3,
    rail=6,
):
    corner = radius / math.sqrt(2)
    low = -12.01
    top = 4
    body = s3d.at(s3d.extrude(name, s3d.rect(tray_w, tray_d, r=5), top - low), z=low)
    boss = mount("mount", low, top, (w - 2 * corner) / 2 - 1.5)
    bosses = s3d.at(boss, on=s3d.ring(4, radius, start=45))
    side = s3d.at(beam("rail", 2 * corner, rail, low, top), x=corner)
    other = s3d.transform(s3d.copy(side), mirror="x")
    cross = s3d.transform(s3d.copy(side), rz=90)
    cross_other = s3d.transform(s3d.copy(cross), mirror="y")
    brace = s3d.at(beam("brace", 2 * radius, rail, low, top), rz=45)
    brace2 = s3d.transform(s3d.copy(brace), mirror="x")
    s3d.join(body, bosses, side, other, cross, cross_other, brace, brace2)
    s3d.pocket(
        body,
        s3d.rect(tray_w - 2 * wall, tray_d - 2 * wall, r=wall / 2),
        depth=top - low - floor,
        on=s3d.Frame((0, 0, top)),
    )
    cup_frames = s3d.ring(4, radius, start=45, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, bore, depth=top - low - floor, on=cup_frames, csk=(bore + 3.19, 80))
    s3d.hole(body, 8, on=cup_frames)
    for frame in cup_frames:
        s3d.hole(body, 3.2, on=s3d.ring(4, 10, on=frame))
    s3d.hole(body, 3.2, on=s3d.grid(2, 2, 32, 32))
    s3d.pocket(body, s3d.slot(17, 3.2), on=s3d.grid(2, 1, 38).turn(rz=90))
    s3d.join(body, tab("tab", wall, t / 2 - top, tray_d, top))
    return body


def beam(name, length, width, low, top):
    profile = s3d.poly(
        [
            (-width / 2, low + width),
            (0, low),
            (width / 2, low + width),
            (width / 2, top - width / 2),
            s3d.arc(center=(0, top - width / 2), r=width / 2, start=0, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)


def mount(name, low, top, radius):
    profile = s3d.poly(
        [
            (0, low),
            (radius - 3, low),
            s3d.spline(
                [(radius - 3, low), (radius, low + 6), (radius, top - 6), (radius - 2, top)]
            ),
            (0, top),
        ]
    )
    return s3d.revolve(name, profile)


def tab(name, width, height, depth, top):
    ob = s3d.extrude(name, s3d.rect(7, width), height)
    s3d.hole(ob, 2, on=s3d.Frame((0, -width / 2, height / 2), normal=(0, -1, 0)))
    return s3d.at(ob, on=s3d.grid(2, 2, 32, depth - width), z=top)
