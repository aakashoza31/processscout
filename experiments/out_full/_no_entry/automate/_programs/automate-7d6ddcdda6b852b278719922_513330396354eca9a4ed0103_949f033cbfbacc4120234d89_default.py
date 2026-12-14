import sand3d as s3d


def electronics_enclosure():
    housing = housing_body()
    sliding_base = base(housing, "sliding_base", x=-21.55, y=14.05, z=4.1)
    return s3d.assembly("electronics_enclosure", housing, sliding_base, sliding_base=sliding_base)


def base(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_base = s3d.at(sliding_base_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_base, frame, kind="prismatic", range=(-0.1, 15.9))
    return sliding_base


def housing_body():
    enclosure_cover_piece = enclosure_cover("enclosure_cover_piece")
    enclosure_cover_piece = s3d.transform(enclosure_cover_piece, x=-0.05, y=0.05, z=10)
    return s3d.group("housing", enclosure_cover_piece)


def sliding_base_body(name):
    base_plate_piece = base_plate(f"{name}_piece")
    base_plate_piece = s3d.transform(base_plate_piece, x=21.5, y=-14, z=-2)
    return s3d.group(name, base_plate_piece)


def enclosure_cover(name, w=54.2, d=39.2, h=20, wall=2, radius=3, land=6, land_height=13.9, bore=2.2, notch_width=3):
    cover = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    cover = s3d.fillet(cover, radius, edges="top")
    cavity = s3d.at(s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall), h - wall), z=-h / 2)
    cover = s3d.cut(cover, cavity)
    cover = screw_lands(cover, w, d, h, wall, land, land_height, bore)
    cover = cable_slots(cover, w, h, wall, notch_width)
    return cover


def screw_lands(cover, w, d, h, wall, land, height, bore):
    frames = s3d.grid(2, 2, w - 2 * wall - land + wall, d - 2 * wall - land + wall)
    support = s3d.extrude("screw_land", s3d.rect(land + wall, land + wall, r=wall), height)
    supports = s3d.at(support, on=frames, z=h / 2 - wall - height)
    cover = s3d.join(cover, supports)
    holes = s3d.grid(
        2,
        2,
        w - 2 * (wall + land / 2 + 0.6),
        d - 2 * (wall + land / 2 + 0.6),
        on=s3d.Frame((0, 0, h / 2 - wall)),
    )
    return s3d.hole(cover, bore, on=holes, depth=12)


def cable_slots(cover, w, h, wall, width):
    profile = s3d.slot(2 * width, width)
    tool = s3d.extrude("cable_slot", profile, wall * 2, both=True)
    tool = s3d.at(tool, ry=90, x=-w / 2, z=-h / 2 + width / 2)
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(cover, tool, opposite)


def base_plate(name, w=50, d=35, t=4):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    cavity = s3d.extrude("cavity", s3d.rect(w - 6, d - 6), t / 2)
    plate = s3d.cut(plate, cavity)
    s3d.hole(plate, 5, on=s3d.grid(2, 2, w - 7, d - 7))
    return plate
