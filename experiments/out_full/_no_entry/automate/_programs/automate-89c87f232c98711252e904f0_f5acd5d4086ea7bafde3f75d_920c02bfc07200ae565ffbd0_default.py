import math
import sand3d as s3d


def raspberry_pi_enclosure():
    fixed_cover = fixed_cover_body()
    sliding_tray = tray(fixed_cover, "sliding_tray", x=-32.96, y=-42.49, z=10.25)
    return s3d.assembly("raspberry_pi_enclosure", fixed_cover, sliding_tray)


def tray(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_tray = s3d.at(sliding_tray_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_tray, frame, kind="prismatic", range=(0, 17.4))
    return sliding_tray


def fixed_cover_body():
    vented_top_cover_piece = vented_top_cover("vented_top_cover_piece")
    s3d.transform(vented_top_cover_piece, x=0.04, y=-0.04, z=19.86)
    return s3d.group("fixed_cover", vented_top_cover_piece)


def sliding_tray_body(name):
    electronics_bottom_tray_piece = electronics_bottom_tray(f"{name}_piece")
    s3d.transform(electronics_bottom_tray_piece, x=33, y=42.44, z=-5.15)
    return s3d.group(name, electronics_bottom_tray_piece)


def vented_top_cover(
    name, w=73.8, d=96.25, h=15.5, skin=2, body_w=62, end_y=42.47, ear_d=7.8, hole_d=3.8, cx=0.53, cy=13.45, skirt=12.5
):
    bottom = -d / 2
    lid = s3d.at(s3d.extrude(name, s3d.rect(body_w, end_y - bottom), skin), y=(end_y + bottom) / 2, z=h / 2 - skin)
    rails = s3d.at(
        s3d.extrude("side", s3d.rect(skin, end_y - bottom), skirt - skin),
        on=s3d.grid(2, 1, body_w - skin),
        y=(end_y + bottom) / 2,
        z=h / 2 - skirt,
    )
    back = s3d.at(s3d.extrude("end", s3d.rect(body_w, skin), skirt - skin), y=end_y - skin / 2, z=h / 2 - skirt)
    lid = s3d.join(lid, rails, back)
    lid = mounts(lid, ear_d, hole_d, h, 33, -42.45, skirt)
    lid = mounts(lid, ear_d, hole_d, h, 25, 44.22, skirt)
    lid = rear_openings(lid, 14.7, 18, bottom, h, skin)
    lid = fan_vents(lid, cx, cy, skin, h)
    lid = s3d.hole(lid, 8, on=(cx, cy))
    lid = s3d.pocket(lid, s3d.rect(18, 2.6, r=0.5), on=s3d.Frame((cx - 17, cy - 19, h / 2)), depth=skin)
    lid = s3d.pocket(lid, s3d.rect(18, 2.6, r=0.5), on=s3d.Frame((cx, cy + 22, h / 2)), depth=skin)
    lid = side_vents(lid, 24.5, cy, skin, h)
    return lid


def mounts(ob, diameter, bore, height, x, y, skirt):
    bosses = s3d.at(
        s3d.extrude("mount", s3d.circle(diameter), skirt), on=s3d.grid(2, 1, 2 * x), y=y, z=height / 2 - skirt
    )
    ob = s3d.join(ob, bosses)
    return s3d.hole(ob, bore, on=s3d.grid(2, 1, 2 * x).move(y=y))


def rear_openings(ob, width, length, y, height, t):
    frame = s3d.Frame((10.05, y + length / 2, 0))
    tool = s3d.extrude("opening", s3d.rect(width, length), height * 2, both=True)
    ob = s3d.cut(ob, s3d.at(tool, on=s3d.grid(2, 1, 18.1, on=frame)))
    ribs = s3d.at(
        s3d.extrude("rib", s3d.rect(t, length), height - t),
        on=s3d.grid(2, 1, 18.1, on=frame),
        x=-width / 2 - t / 2,
        z=-height / 2,
    )
    return s3d.join(ob, ribs)


def fan_vents(ob, x, y, t, h):
    frame = s3d.Frame((x, y, 0))
    for inner, outer in ((29.38, 32.835), (34.77, 38.11)):
        slot = s3d.revolve(
            "arc_vent", [(inner, h / 2 - t), (outer, h / 2 - t), (outer, h / 2), (inner, h / 2)], angle=40
        )
        slot = s3d.at(slot, x=0, y=-22, rz=65)
        ob = s3d.cut(ob, s3d.at(slot, on=s3d.ring(3, 0, on=frame)))
    return ob


def side_vents(ob, x, y, t, h):
    frame = s3d.Frame((x, y - 6, h / 2))
    return s3d.pocket(ob, s3d.rect(2, 11.8), depth=t, on=s3d.grid(2, 4, 4, 13.2, on=frame))


def electronics_bottom_tray(
    name,
    w=83.5,
    d=96.25,
    h=10.3,
    wall=2,
    floor=2,
    lug_d=8.5,
    bore=2.8,
    boss_d=5.8,
    boss_h=3.5,
    ear_h=3.5,
    vent_w=26,
    vent_d=5,
    pitch=9.25,
):
    half_w = 31
    ymin = -d / 2
    ymax = 42.47
    bottom = -h / 2
    tray = s3d.at(s3d.extrude(name, s3d.rect(2 * half_w, ymax - ymin, r=wall), h), y=(ymax + ymin) / 2, z=bottom)
    s3d.pocket(
        tray,
        s3d.rect(2 * (half_w - wall), ymax - ymin - 2 * wall),
        depth=h - floor,
        on=s3d.Frame((0, (ymax + ymin) / 2, h / 2)),
    )
    add_ears(tray, 37.5, 39.67, half_w, lug_d, ear_h, bottom, 4.5)
    add_ears(tray, 37.5, -35.33, half_w, lug_d, ear_h, bottom, 4.5)
    add_corners(tray, 25, 44.22, 7.8, h, bottom, bore)
    add_corners(tray, 33, -42.45, 7.8, h, bottom, bore)
    boss = s3d.extrude("board_boss", s3d.circle(boss_d), boss_h + floor)
    s3d.join(tray, s3d.at(boss, on=s3d.grid(2, 2, 49, 58).move(y=6.62, z=bottom)))
    s3d.hole(tray, bore, depth=5, on=s3d.grid(2, 2, 49, 58, on=s3d.Frame((0, 6.62, bottom), normal=(0, 0, -1))))
    vents = s3d.extrude("vents", s3d.ellipse(vent_w, vent_d), h * 2, both=True)
    s3d.cut(tray, s3d.at(vents, on=s3d.grid(1, 8, 0, pitch).move(y=-4.125)))
    trim_rim(tray, half_w - wall / 2, -2, 78, wall / 2, h / 2 - wall, h)
    trim_rim(tray, -half_w + wall / 2, -28, 12, wall * 2, 0, h)
    trim_rim(tray, -half_w + wall / 2, -6, 21, wall * 2, 0, h)
    trim_rim(tray, -half_w + wall / 2, 27, 12, wall * 2, wall, h)
    notch = s3d.extrude("end_notch", s3d.rect(14, wall * 2), h * 2, both=True)
    s3d.cut(tray, s3d.at(notch, y=ymax, z=floor))
    return tray


def trim_rim(tray, x, y, length, width, z, height):
    tool = s3d.extrude("rim_relief", s3d.rect(width, length), height)
    s3d.cut(tray, s3d.at(tool, x=x, y=y, z=z))


def add_ears(tray, x, y, half_w, diameter, height, z, hole_d):
    tab = s3d.extrude("ear", s3d.circle(diameter), height)
    web = s3d.at(
        s3d.extrude(
            "ear_web",
            s3d.poly(
                [(-1, -diameter), (x - half_w, -diameter / 2), (x - half_w, diameter / 2), (-1, diameter)], fillet=2
            ),
            height,
        ),
        x=-(x - half_w),
    )
    s3d.join(tab, web)
    s3d.hole(tab, hole_d, on=tab.face("top"))
    tab = s3d.at(tab, x=x, y=y, z=z)
    twin = s3d.transform(s3d.copy(tab), mirror="x")
    s3d.join(tray, tab, twin)


def add_corners(tray, x, y, diameter, height, z, hole_d):
    pad = s3d.extrude("corner", s3d.circle(diameter), height)
    s3d.hole(pad, hole_d, on=pad.face("top"), depth=height - 2)
    pad = s3d.at(pad, x=x, y=y, z=z)
    twin = s3d.transform(s3d.copy(pad), mirror="x")
    s3d.join(tray, pad, twin)
