import sand3d as s3d


def sliding_fixture():
    fixed_support = fixed_support_body()
    rising_carriage = elevating_carriage(
        fixed_support, "rising_carriage", x=-0.01, y=164.99, z=639.98, rx=-180, rz=-180
    )
    cross_slide = slide(rising_carriage, "cross_slide", z=-240, ry=-90, rz=180)
    return s3d.assembly("sliding_fixture", fixed_support, rising_carriage, cross_slide)


def elevating_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rising_carriage = s3d.at(rising_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rising_carriage, frame, kind="prismatic", range=(0, 640))
    return rising_carriage


def slide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cross_slide = s3d.at(cross_slide_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cross_slide, frame, kind="prismatic", range=(-60, 60))
    return cross_slide


def fixed_support_body():
    base_block = s3d.transform(block("base_block", 620, 330, 640), x=-0.01, y=-0.01, z=319.98)
    part_b_piece = s3d.transform(part_b("part_b"), x=-0.01, y=-0.01, z=647.48)
    return s3d.group("fixed_support", base_block, part_b_piece)


def rising_carriage_body(name):
    rising_carriage_piece = s3d.transform(block(f"{name}_piece", 600, 260, 240), x=0, y=-130, z=-120)
    return s3d.group(name, rising_carriage_piece)


def cross_slide_body(name):
    cross_slide_piece = s3d.transform(block(f"{name}_piece", 600, 260, 380), x=-190, y=130, z=0, ry=90)
    return s3d.group(name, cross_slide_piece)


def block(name, sx=620, sy=330, sz=640):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def part_b(name, w=620, d=330, t=15):
    rail = 1
    side = s3d.extrude("side_rail", s3d.rect(rail, d), t, both=True)
    side = s3d.at(side, x=-w / 2 + rail / 2)
    other = s3d.transform(s3d.copy(side), mirror="x")
    end = s3d.extrude("end_rail", s3d.rect(w, rail), t, both=True)
    end = s3d.at(end, y=d / 2 - rail / 2)
    return s3d.join(side, other, end)
