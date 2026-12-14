import sand3d as s3d

DIVERTER_LENGTH = 80.0
DIVERTER_WIDTH = 60.0
BASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 3.0
CHANNEL_WIDTH = 12.0
CENTRAL_LEN = 40.0
BRANCH_LEN = 35.0
BRANCH_ANGLE = 45.0
HOLE_RADIUS = 5.0
HOLE_SPACING = 40.0
CHAMFER_DISTANCE = 0.8

part = s3d.box("Diverter", DIVERTER_LENGTH, DIVERTER_WIDTH, BASE_HEIGHT)
channel_height = BASE_HEIGHT + 2 * WALL_THICKNESS
central = s3d.box("Central channel cutter", CHANNEL_WIDTH, CENTRAL_LEN, channel_height)
central = s3d.at(central, z=BASE_HEIGHT / 2 - channel_height / 2)
part = s3d.cut(part, central)
branch_offset = CENTRAL_LEN / 2 + BRANCH_LEN / 2
branch = s3d.box("Branch channel cutter", CHANNEL_WIDTH, BRANCH_LEN, channel_height)
branch = s3d.at(branch, y=branch_offset, z=BASE_HEIGHT / 2 - channel_height / 2, rz=BRANCH_ANGLE)
part = s3d.cut(part, branch)
branch = s3d.box("Branch channel cutter", CHANNEL_WIDTH, BRANCH_LEN, channel_height)
branch = s3d.at(branch, y=branch_offset, z=BASE_HEIGHT / 2 - channel_height / 2, rz=-BRANCH_ANGLE)
part = s3d.cut(part, branch)
hole_frames = s3d.grid(2, 1, HOLE_SPACING, on=s3d.Frame((0, 0, BASE_HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(part, 2 * HOLE_RADIUS, on=hole_frames, depth=DIVERTER_WIDTH + 2 * WALL_THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER_DISTANCE, angle=45)
