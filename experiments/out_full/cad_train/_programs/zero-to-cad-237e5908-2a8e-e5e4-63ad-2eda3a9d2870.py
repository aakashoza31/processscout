import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 5.0
HOLE_DIAMETER = 12.0
CHAMFER_DISTANCE = 2.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
MOUNT_HOLE_DIA = 6.0
MOUNT_SPACING = 20.0

block = s3d.box("Enclosed hollow block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
cavity = s3d.at(s3d.box("Shell cavity", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
block = s3d.cut(block, cavity)
s3d.hole(block, HOLE_DIAMETER)
# Mount bores pierce the side walls at the source's specified coordinates.
x_face_frames = s3d.grid(2, 1, MOUNT_SPACING, on=s3d.Frame((BLOCK_LENGTH / 2 - (BLOCK_HEIGHT - WALL_THICKNESS) / 2, 0, BLOCK_HEIGHT / 2), normal=(1, 0, 0)))
s3d.hole(block, MOUNT_HOLE_DIA, depth=BLOCK_HEIGHT - WALL_THICKNESS, on=x_face_frames)
y_face_frames = s3d.grid(2, 1, MOUNT_SPACING, on=s3d.Frame((0, BLOCK_WIDTH / 2 - (BLOCK_LENGTH - WALL_THICKNESS) / 2, BLOCK_HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(block, MOUNT_HOLE_DIA, depth=BLOCK_LENGTH - WALL_THICKNESS, on=y_face_frames)
# A transverse rectangular notch crosses the two Y walls.
rib = s3d.at(s3d.box("Y-wall rib pocket", RIB_THICKNESS, BLOCK_LENGTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2)
block = s3d.cut(block, rib)
# Two top slots open into the hollow interior.
s3d.pocket(block, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BLOCK_HEIGHT - WALL_THICKNESS, on=s3d.grid(1, 2, 0, BLOCK_WIDTH / 2, on=block.face("top")))
s3d.chamfer(block, CHAMFER_DISTANCE, edges="top")