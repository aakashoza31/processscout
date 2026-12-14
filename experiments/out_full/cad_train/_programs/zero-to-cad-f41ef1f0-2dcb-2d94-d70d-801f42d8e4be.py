import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 40.0
WALL_THICKNESS = 2.0
SHELF_HEIGHT = 10.0
SHELF_DEPTH = 15.0
RIB_COUNT = 4
RIB_WIDTH = 3.0
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 30.0

RIB_SPACING = (SHELF_DEPTH - RIB_COUNT * RIB_WIDTH) / (RIB_COUNT + 1)
RIB_PITCH = RIB_WIDTH + RIB_SPACING
SHELF_BOTTOM = HEIGHT - SHELF_HEIGHT
CAVITY_LENGTH = LENGTH - 2 * WALL_THICKNESS
CAVITY_WIDTH = WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = HEIGHT - 2 * WALL_THICKNESS

base = s3d.box("enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", CAVITY_LENGTH, CAVITY_WIDTH, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(base, cavity)
shelf = s3d.at(s3d.box("shelf", LENGTH, SHELF_DEPTH, SHELF_HEIGHT), y=WIDTH / 2 + SHELF_DEPTH / 2, z=SHELF_BOTTOM)
s3d.join(base, shelf)
rib_x = -LENGTH / 2 + WALL_THICKNESS + RIB_PITCH * (RIB_COUNT + 1) / 2 - RIB_WIDTH / 2
rib_y = WIDTH / 2 + SHELF_DEPTH - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, SHELF_DEPTH - 2 * WALL_THICKNESS, SHELF_HEIGHT - 2 * WALL_THICKNESS), x=rib_x, y=rib_y, z=SHELF_BOTTOM + WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_PITCH))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
mount_frame = s3d.Frame((0, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y, on=mount_frame)
hole_frames = hole_frames.move(y=SHELF_DEPTH / 2)
s3d.hole(base, MOUNT_HOLE_DIA, depth=LENGTH + 2 * WALL_THICKNESS, on=hole_frames)
