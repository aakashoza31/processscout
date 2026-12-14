import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_THICKNESS = 12.0
HOLD_RADIUS = 15.0
HOLD_DEPTH = 8.0
POCKET_WIDTH = 5.0
POCKET_HEIGHT = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_DIST = 1.5

handle = s3d.box("Handle", HANDLE_WIDTH, HANDLE_LENGTH, HANDLE_THICKNESS)
hold_tool = s3d.at(s3d.cylinder("HoldCut", HOLD_RADIUS * 2, HANDLE_WIDTH), x=0, y=HANDLE_LENGTH / 2, z=HANDLE_THICKNESS - HOLD_DEPTH + HANDLE_THICKNESS / 2, ry=90)
s3d.cut(handle, hold_tool)
pocket_x = HANDLE_WIDTH / 2 - POCKET_WIDTH / 2
pocket_tool = s3d.box("PocketCut", POCKET_WIDTH, HANDLE_LENGTH, POCKET_HEIGHT)
pockets = [s3d.at(s3d.copy(pocket_tool), x=x, z=(HANDLE_THICKNESS - POCKET_HEIGHT) / 2) for x in (pocket_x, -pocket_x)]
s3d.delete(pocket_tool)
s3d.cut(handle, pockets)
s3d.hole(handle, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING))
s3d.chamfer(handle, CHAMFER_DIST, edges="top")