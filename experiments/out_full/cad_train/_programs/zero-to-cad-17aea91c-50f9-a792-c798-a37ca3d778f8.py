import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RHOMBUS_DIAGONAL = 12.0
GRID_ROWS = 4
GRID_COLS = 5
CORNER_OFFSET = 5.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
rhombus = s3d.extrude("rhombus cutter", s3d.polygon(4, RHOMBUS_DIAGONAL / 2), PLATE_THICKNESS * 2)
rhombus = s3d.at(rhombus, rz=45)
rhombus_frames = s3d.grid(GRID_COLS, GRID_ROWS, PLATE_LENGTH / (GRID_COLS + 1), PLATE_WIDTH / (GRID_ROWS + 1))
s3d.cut(plate, s3d.at(rhombus, on=rhombus_frames, z=-PLATE_THICKNESS / 2))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_OFFSET, PLATE_WIDTH - 2 * CORNER_OFFSET).move(x=0, y=0))