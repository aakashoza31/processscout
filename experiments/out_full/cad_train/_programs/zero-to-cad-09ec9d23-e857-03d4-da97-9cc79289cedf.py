import sand3d as s3d
BOX_LENGTH = 40.0
BOX_WIDTH = 20.0
BOX_HEIGHT = 15.0
WALL_THICKNESS = 2.0
LEASH_SLOT_WIDTH = 5.0
LEASH_SLOT_HEIGHT = 8.0
outer = s3d.box("Enclosure", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
inner = s3d.at(s3d.box("Hollow", BOX_LENGTH - 2 * WALL_THICKNESS, BOX_WIDTH - 2 * WALL_THICKNESS, BOX_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
slot_depth = 2 * WALL_THICKNESS
slot = s3d.at(s3d.box("Leash slot", LEASH_SLOT_WIDTH, slot_depth + WALL_THICKNESS / 10, LEASH_SLOT_HEIGHT), y=BOX_WIDTH / 2 - slot_depth / 2, z=WALL_THICKNESS + LEASH_SLOT_HEIGHT / 2)
s3d.cut(outer, slot)