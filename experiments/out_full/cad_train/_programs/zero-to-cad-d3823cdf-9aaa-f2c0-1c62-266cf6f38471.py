import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
BORE_DIAMETER = 20.0
LATTICE_CELL_SIZE = 12.0
LATTICE_BEAM_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0

result = s3d.box("Result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="all", angle=30)
s3d.hole(result, BORE_DIAMETER, on=(0, 0))
side_cutter = s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIAMETER, BLOCK_LENGTH + 2 * (CHAMFER_DISTANCE + 2 * LATTICE_BEAM_RADIUS))
s3d.cut(result, s3d.at(side_cutter, y=-MOUNT_HOLE_SPACING / 2, z=BLOCK_HEIGHT / 2, ry=90), s3d.at(s3d.copy(side_cutter), y=MOUNT_HOLE_SPACING / 2, z=BLOCK_HEIGHT / 2, ry=90))