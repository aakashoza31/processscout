import sand3d as s3d


def retractable_eraser():
    eraser_carriage = eraser_carriage_body()
    sliding_casing = casing(eraser_carriage, "sliding_casing", y=1.45, z=7.8, rx=-90)
    return s3d.assembly("retractable_eraser", eraser_carriage, sliding_casing)


def casing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    eraser_casing = s3d.at(sliding_casing_body(name), on=frame)
    s3d.joint(f"{name}_slide", eraser_casing, frame, kind="prismatic", range=(-51.7, 0))
    return eraser_casing


def eraser_carriage_body():
    actuator = s3d.transform(
        eraser_actuator("eraser_carriage_eraser_actuator"), x=0, y=-1.05, z=7.8, rx=-90, ry=0, rz=0
    )
    eraser_piece = s3d.transform(eraser("eraser_carriage_eraser"), x=0, y=-28.05, z=7.8, rx=90, ry=0, rz=0)
    return s3d.group("eraser_carriage", actuator, eraser_piece)


def sliding_casing_body(name):
    piece = s3d.transform(eraser_casing(f"{name}_piece"), x=0, y=0, z=24.35, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def eraser_casing(name, width=27.6, depth=15.6, length=59.3, wall=2, side_wall=1, slot=3.8, lip=1.2):
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), wall), z=-length / 2)
    rail = retaining_channel(width, depth, length - wall, wall, side_wall, slot, lip)
    rail = s3d.at(rail, z=-length / 2 + wall)
    opposite = s3d.transform(s3d.copy(rail), mirror="y")
    return s3d.join(base, rail, opposite)


def retaining_channel(width, depth, height, wall, side_wall, slot, lip):
    x = width / 2
    y = depth / 2
    inner = x - side_wall
    tip = inner - side_wall
    gap = slot / 2
    outline = s3d.poly(
        [
            (-x, y),
            (x, y),
            (x, gap),
            (tip, gap),
            (tip, gap + lip),
            (inner, gap + lip),
            (inner, y - wall),
            (-inner, y - wall),
            (-inner, gap + lip),
            (-tip, gap + lip),
            (-tip, gap),
            (-x, gap),
        ]
    )
    return s3d.extrude("retaining_channel", outline, height)


def eraser_actuator(
    name,
    length=30.4,
    width=10.9,
    height=5,
    deck_t=2,
    end_t=1,
    shoulder_x=12.45,
    notch_x=11.45,
    tongue_w=3,
    end_w=6,
    corner_w=2,
):
    deck = s3d.at(s3d.extrude(name, s3d.rect(2 * notch_x, width), deck_t), z=height / 2 - deck_t)
    wing = s3d.at(
        s3d.extrude("corner feet", s3d.rect(shoulder_x - notch_x, corner_w), height),
        on=s3d.grid(2, 2, shoulder_x + notch_x, width - corner_w),
        z=-height / 2,
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(length / 2 - notch_x, tongue_w), deck_t),
        on=s3d.grid(2, 1, length / 2 + notch_x),
        z=height / 2 - deck_t,
    )
    end = end_support(length / 2, end_t, end_w, tongue_w, height)
    opposite = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.join(deck, wing, tongue, end, opposite)


def end_support(end_x, thickness, width, crest, height):
    bevel = (width - crest) / 2
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (width / 2, height / 2 - bevel),
            (crest / 2, height / 2),
            (-crest / 2, height / 2),
            (-width / 2, height / 2 - bevel),
        ]
    )
    frame = s3d.Frame((end_x - thickness, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.extrude("end support", profile, thickness, on=frame)


def eraser(name):
    return s3d.extrude(name, s3d.rect(23.0, 11.0), 55.0, both=True)
