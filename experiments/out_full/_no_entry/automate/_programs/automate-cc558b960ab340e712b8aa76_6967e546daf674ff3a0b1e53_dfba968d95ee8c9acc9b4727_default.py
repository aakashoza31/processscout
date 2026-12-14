import math

import sand3d as s3d


def storage_case():
    base_carriage = base_carriage_body()
    tray_carriage = carriage(base_carriage, "tray_carriage", x=-0.05, y=1.5, z=57.57)
    cover_carriage = sliding_carriage(tray_carriage, "cover_carriage", z=165.86, rx=180)
    return s3d.assembly("storage_case", base_carriage, tray_carriage, cover_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tray_carriage = s3d.at(tray_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", tray_carriage, frame, kind="prismatic", range=(-57.6, 0))
    return tray_carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_carriage = s3d.at(cover_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", cover_carriage, frame, kind="prismatic", range=(0, 71.4))
    return cover_carriage


def base_carriage_body():
    base_shell_piece = base_shell("base_shell_piece")
    base_shell_piece = s3d.transform(base_shell_piece, x=-0.05, y=-1.5, z=12.5, rx=0, ry=0, rz=0)
    return s3d.group("base_carriage", base_shell_piece)


def tray_carriage_body(name):
    piece = center_tray(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=17.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def cover_carriage_body(name):
    piece = top_cover(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=81.93, rx=0, ry=0, rz=180)
    return s3d.group(name, piece)


def base_shell(name, w=140, d=110, h=25, radius=15, wall=4, lip=1.5, floor=2, recess=10, rib=3, rib_pitch=77):
    tray = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    tray = stepped_cavity(tray, w, d, h, radius, wall, lip, floor, recess)
    tray = dividers(tray, w, d, h, wall, floor, recess, rib, rib_pitch)
    return tray


def stepped_cavity(tray, w, d, h, radius, wall, lip, floor, recess):
    corner = radius - wall
    top = s3d.Frame((0, 0, h / 2))
    s3d.pocket(tray, s3d.rect(w - 2 * lip, d - 2 * lip, r=radius + wall - lip), depth=recess, on=top)
    s3d.pocket(tray, s3d.rect(w - 2 * wall, d - 2 * wall, r=radius), depth=h - floor, on=top)
    return tray


def dividers(tray, w, d, h, wall, floor, recess, rib, pitch):
    bottom = -h / 2 + floor
    height = h - floor - recess
    rails = s3d.extrude("rails", s3d.rect(rib, d - 2 * wall), height)
    rails = s3d.at(rails, on=s3d.grid(2, 1, pitch).move(z=bottom))
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(pitch - rib, rib), height), y=rib / 2, z=bottom)
    return s3d.join(tray, rails, bridge)


def center_tray(name, w=140, d=110, h=35, wall=1.5, band=2.5, floor=2, corner=15, pad_height=16, tip=15.59):
    main = s3d.extrude(name, s3d.rect(w - 2 * band, d - 2 * band, r=corner - band), h, both=True)
    belt = s3d.extrude("belt", s3d.rect(w, d, r=corner), h - 20, both=True)
    main = s3d.join(main, belt)
    cavity = s3d.at(
        s3d.extrude("inside", s3d.rect(w - 2 * (band + wall), d - 2 * (band + wall), r=corner), h - floor),
        z=-h / 2 + floor,
    )
    main = s3d.cut(main, cavity)
    pad = support_pad("pad", d / 2 - band - wall, corner, tip, pad_height, h, floor)
    opposite = s3d.transform(s3d.copy(pad), mirror="y")
    return s3d.join(main, pad, opposite)


def support_pad(name, back, radius, tip, height, h, floor):
    span = radius * 1.5
    neck = radius / 2
    outline = s3d.poly(
        [
            (-span, back),
            s3d.arc(center=(-span, back - radius), r=radius, start=90, end=0),
            s3d.spline([(-span + radius, back - radius), (-neck, tip + height / 2), (-neck, tip)]),
            (neck, tip),
            s3d.spline([(neck, tip), (neck, tip + height / 2), (span - radius, back - radius)]),
            s3d.arc(center=(span, back - radius), r=radius, start=180, end=90),
            (-span, back),
        ]
    )
    pad = s3d.at(s3d.extrude(name, outline, height), z=-h / 2 + floor)
    return s3d.fillet(pad, height / 4, edges="top")


def top_cover(name, w=140, d=110, h=25, wall=3, corner=12):
    shell = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    cavity = s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h - wall, both=True)
    cavity = s3d.at(cavity, z=wall / 2)
    s3d.cut(shell, cavity)
    return shell
