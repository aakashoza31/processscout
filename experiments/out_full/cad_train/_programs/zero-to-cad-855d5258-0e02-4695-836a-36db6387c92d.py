import sand3d as s3d
HANDLE_LENGTH = 80
HANDLE_THICKNESS = 20
HANDLE_WIDTH = 35
WALL_THICKNESS = 5
PIN_DIAMETER = 6
PIN_OFFSET_FROM_END = 20
CHAMFER_SIZE = 1
POCKET_WIDTH = 10
POCKET_HEIGHT = 5
POCKET_DEPTH = 4
GRIP_DIAMETER = 4
GRIP_DEPTH = 2
GRIP_SPACING = 10
GRIP_ROWS = 2
GRIP_COLS = 3
radius = HANDLE_THICKNESS / 2
pin_x = WALL_THICKNESS + PIN_DIAMETER / 2 - HANDLE_WIDTH / 2
pin_y = 0
pocket_center_x = HANDLE_WIDTH - WALL_THICKNESS - POCKET_WIDTH / 2 - HANDLE_WIDTH / 2
pocket_center_y = 0
profile = s3d.poly([(-HANDLE_WIDTH / 2, -HANDLE_THICKNESS / 2), (-HANDLE_WIDTH / 2, HANDLE_THICKNESS / 2), (HANDLE_WIDTH / 2 - radius, HANDLE_THICKNESS / 2), s3d.arc(center=(HANDLE_WIDTH / 2 - radius, 0), r=radius, start=90, end=-90)])
handle = s3d.extrude("Handle", profile, HANDLE_LENGTH)
s3d.hole(handle, PIN_DIAMETER, on=s3d.Frame((pin_x, pin_y, HANDLE_LENGTH)))
s3d.pocket(handle, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((pocket_center_x, pocket_center_y, HANDLE_LENGTH)))
grips = s3d.grid(GRIP_COLS, GRIP_ROWS, GRIP_SPACING, GRIP_SPACING, on=s3d.Frame((-HANDLE_WIDTH / 2, 0, HANDLE_LENGTH / 2), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.pocket(handle, s3d.circle(GRIP_DIAMETER), depth=GRIP_DEPTH, on=grips)
s3d.chamfer(handle, CHAMFER_SIZE, angle=20)