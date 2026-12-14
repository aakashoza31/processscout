import sand3d as s3d

OUTER_RADIUS = 110
INNER_RADIUS = 80
CROSS_HALF_WIDTH = 10
THICKNESS = 5.08
SLOT_LENGTH = 15
SLOT_WIDTH = 5.08
SLOT_CENTER_RADIUS = 95

plate = s3d.cylinder("plate", OUTER_RADIUS * 2, THICKNESS)
quadrant = s3d.cylinder("quadrant", INNER_RADIUS * 2, THICKNESS)
cutouts = []
for sx in (-1, 1):
    for sy in (-1, 1):
        clip = s3d.at(s3d.box("clip", INNER_RADIUS - CROSS_HALF_WIDTH, INNER_RADIUS - CROSS_HALF_WIDTH, THICKNESS * 2), x=sx * (INNER_RADIUS + CROSS_HALF_WIDTH) / 2, y=sy * (INNER_RADIUS + CROSS_HALF_WIDTH) / 2, z=-THICKNESS / 2)
        cutouts.append(s3d.intersect(s3d.copy(quadrant), clip))
s3d.delete(quadrant)
s3d.cut(plate, cutouts)

# Radial slot placements: explicit polar centres and their matching radial rotations.
SLOT_FRAMES = [
    s3d.Frame((89.25, 32.49, -THICKNESS / 2)).turn(rz=20),
    s3d.Frame((72.77, 61.06, -THICKNESS / 2)).turn(rz=40),
    s3d.Frame((-82.27, 47.50, -THICKNESS / 2)).turn(rz=150),
    s3d.Frame((-93.54, 32.49, -THICKNESS / 2)).turn(rz=160),
    s3d.Frame((-89.25, -32.49, -THICKNESS / 2)).turn(rz=200),
    s3d.Frame((-72.77, -61.06, -THICKNESS / 2)).turn(rz=220),
    s3d.Frame((-16.50, -93.56, -THICKNESS / 2)).turn(rz=260),
    s3d.Frame((16.50, -93.56, -THICKNESS / 2)).turn(rz=280),
    s3d.Frame((72.77, -61.06, -THICKNESS / 2)).turn(rz=320),
    s3d.Frame((89.25, -32.49, -THICKNESS / 2)).turn(rz=340),
]
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS * 2), on=SLOT_FRAMES)
s3d.cut(plate, slots)
