import sand3d as s3d

CLIP_WIDTH = 80.0
CLIP_HEIGHT = 30.0
CLIP_DEPTH = 15.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
SLOT_OFFSET = 10.0
CHAMFER_SIZE = 1.0

inner_x = CLIP_WIDTH - 2 * WALL_THICKNESS
inner_y = CLIP_HEIGHT - 2 * WALL_THICKNESS
inner_z = CLIP_DEPTH - 2 * WALL_THICKNESS
base = s3d.box("clip", CLIP_WIDTH, CLIP_HEIGHT, CLIP_DEPTH)
cavity = s3d.at(s3d.box("cavity", inner_x, inner_y, inner_z), z=WALL_THICKNESS)
s3d.cut(base, cavity)
front_opening_depth = 2 * WALL_THICKNESS
front_opening = s3d.at(s3d.box("front opening", inner_x, front_opening_depth, CLIP_DEPTH + 2 * WALL_THICKNESS), y=CLIP_HEIGHT / 2 - front_opening_depth / 2 + WALL_THICKNESS)
s3d.cut(base, front_opening)
slot_center_y = -CLIP_HEIGHT / 2 + SLOT_OFFSET + SLOT_HEIGHT / 2
side_slot = s3d.at(s3d.box("side slot", WALL_THICKNESS + 2 * WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), x=CLIP_WIDTH / 2 - WALL_THICKNESS / 2, y=slot_center_y, z=CLIP_DEPTH / 2)
s3d.cut(base, side_slot)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=1)