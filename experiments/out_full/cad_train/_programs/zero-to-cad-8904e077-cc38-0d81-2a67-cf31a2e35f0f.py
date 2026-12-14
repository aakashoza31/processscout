import sand3d as s3d

OVERALL_LENGTH = 60.0
OVERALL_DIAMETER = 40.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
CLEARANCE_HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0

housing = s3d.cylinder("Housing", OVERALL_DIAMETER, OVERALL_LENGTH)
s3d.hole(housing, CLEARANCE_HOLE_DIAMETER)
side_plane = s3d.Frame((0, 0, OVERALL_LENGTH * 0.495), normal=(0, 1, 0))
mount_frames = s3d.grid(2, 2, OVERALL_DIAMETER - 2 * WALL_THICKNESS, OVERALL_LENGTH * (0.66 - 0.33), on=side_plane)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, depth=OVERALL_LENGTH, on=mount_frames)
s3d.chamfer(housing, CHAMFER_SIZE, angle=1)
