import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 30
WALL_THICKNESS = 4
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 40
CENTER_HOLE_DIA = 8
SLOT_WIDTH = 6
SLOT_HEIGHT = 20
CHAMFER_SIZE = 1
POCKET_LEN = 60
POCKET_WIDTH = 30
FILLET_RADIUS = 3
BACK_POCKET_LEN = 40
BACK_POCKET_WIDTH = 20
BACK_POCKET_DEPTH = 6

pocket_depth = BLOCK_HEIGHT - 3 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS
cut_depth = BLOCK_LENGTH / 2 + cutter_extra
through_depth = BLOCK_HEIGHT + 2 * cutter_extra

outer = s3d.box("Enclosure", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
s3d.hole(outer, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_SPACING / 2, 0), (MOUNT_HOLE_SPACING / 2, 0)], depth=through_depth)
s3d.hole(outer, CENTER_HOLE_DIA, depth=through_depth)
slot = s3d.at(s3d.box("Side slot cutter", cut_depth, SLOT_HEIGHT, SLOT_WIDTH), x=BLOCK_LENGTH / 2 - cut_depth / 2, z=BLOCK_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(outer, slot)
interior = s3d.at(s3d.box("Interior cavity cutter", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, interior)
front_depth = pocket_depth + cutter_extra
front = s3d.at(s3d.box("Front pocket cutter", POCKET_LEN, front_depth, POCKET_WIDTH), y=BLOCK_WIDTH / 2 - front_depth / 2, z=BLOCK_HEIGHT / 2 - POCKET_WIDTH / 2)
s3d.cut(outer, front)
back_depth = BACK_POCKET_DEPTH + cutter_extra
rear = s3d.at(s3d.box("Rear pocket cutter", BACK_POCKET_LEN, back_depth, BACK_POCKET_WIDTH), y=-BLOCK_WIDTH / 2 + back_depth / 2, z=BLOCK_HEIGHT / 2 - BACK_POCKET_WIDTH / 2)
s3d.cut(outer, rear)