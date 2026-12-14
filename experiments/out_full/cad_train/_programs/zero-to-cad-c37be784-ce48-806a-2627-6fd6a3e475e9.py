import sand3d as s3d

JAW_LENGTH = 80.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
CONCAVE_POCKET_DEPTH = 5.0
CONCAVE_POCKET_WIDTH = 20.0
POCKET_START = 20.0
POCKET_LENGTH = 30.0
THREAD_MAJOR_DIA = 12.0
THREAD_MINOR_DIA = 10.0
THREAD_PITCH = 2.0
THREAD_LENGTH = 25.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0

jaw = s3d.tube("Jaw", OUTER_RADIUS * 2, INNER_RADIUS * 2, JAW_LENGTH)
s3d.chamfer(jaw, CHAMFER_SIZE, angle=45)
pocket_depth = POCKET_LENGTH + CHAMFER_SIZE * 2
pocket_tool = s3d.at(s3d.cylinder("Concave pocket cutter", CONCAVE_POCKET_WIDTH, pocket_depth), x=OUTER_RADIUS - CONCAVE_POCKET_DEPTH, y=-(POCKET_LENGTH + CHAMFER_SIZE * 2) / 2, z=POCKET_START + POCKET_LENGTH / 2, rx=90)
s3d.cut(jaw, pocket_tool)
clearance_tool = s3d.at(s3d.cylinder("Clearance cutter", THREAD_MINOR_DIA, THREAD_LENGTH + CHAMFER_SIZE * 2), y=-(THREAD_LENGTH + CHAMFER_SIZE * 2) / 2, rx=90)
s3d.cut(jaw, clearance_tool)
hole_frames = s3d.ring(3, OUTER_RADIUS - 2, on=s3d.Frame((0, -MOUNT_HOLE_OFFSET, JAW_LENGTH - MOUNT_HOLE_OFFSET), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(jaw, MOUNT_HOLE_DIA, depth=20.0, on=hole_frames)
