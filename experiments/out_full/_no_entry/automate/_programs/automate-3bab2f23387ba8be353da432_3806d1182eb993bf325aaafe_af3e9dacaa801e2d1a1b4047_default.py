import sand3d as s3d


def sliding_guide():
    rail_support = rail_support_body()
    moving_rod = slider(rail_support, "moving_rod", x=9.96, y=2.99, z=41.94)
    return s3d.assembly("sliding_guide", rail_support, moving_rod)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_rod = s3d.at(moving_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_rod, frame, kind="prismatic", range=(-8.4, 8.4))
    return moving_rod


def rail_support_body():
    perforated_rail_piece = perforated_rail("rail_support_piece")
    perforated_rail_piece = s3d.transform(perforated_rail_piece, x=-0.04, y=-2.01, z=43.09, rx=0, ry=0, rz=0)
    return s3d.group("rail_support", perforated_rail_piece)


def moving_rod_body(name):
    piece = guide_rod(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def perforated_rail(
    name,
    length=224,
    depth=10,
    height=23.9,
    pitch=20,
    count=10,
    outer_d=18,
    inner_d=12,
    bore_d=8,
    skin=2,
    tab_length=12,
    mount_d=4,
):
    span = length - 2 * tab_length
    rail = s3d.extrude(name, s3d.rect(span, depth), height, both=True)
    slots = s3d.grid(count, 1, pitch).move(y=depth / 2)
    annular_slots(rail, slots, outer_d, inner_d, height - 2 * skin)
    s3d.hole(rail, bore_d, on=slots)
    tab = mounting_tab("tab", tab_length, depth, height, mount_d)
    tab = s3d.at(tab, x=span / 2)
    twin = s3d.transform(s3d.copy(tab), mirror="x")
    return s3d.join(rail, tab, twin)


def annular_slots(rail, frames, outer_d, inner_d, length):
    tool = s3d.extrude("annular_slot", s3d.circle(outer_d), length, both=True)
    s3d.hole(tool, inner_d)
    s3d.cut(rail, s3d.at(tool, on=frames))


def mounting_tab(name, length, depth, height, bore_d):
    bevel = (depth - bore_d) / 2
    outline = s3d.poly(
        [
            (0, -height / 2),
            (length, -height / 2),
            (length, -bevel),
            (length - bevel, 0),
            (bevel, 0),
            (0, bevel),
        ]
    )
    tab = s3d.extrude(name, outline, depth, both=True)
    tab = s3d.at(tab, rx=90)
    s3d.hole(
        tab,
        bore_d,
        on=s3d.Frame((length / 2, -depth / 2, -height / 2 + length / 2), (0, -1, 0)),
        csk=(depth, 90),
    )
    return tab


def guide_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 83.8, both=True))
