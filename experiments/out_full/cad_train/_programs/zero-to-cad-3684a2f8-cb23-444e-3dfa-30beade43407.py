import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 30
CLAMP_THICKNESS = 10
LIP_THICKNESS = 4
LIP_HEIGHT = 12
SET_SCREW_DIA = 4
SET_SCREW_THREAD_DIA = 3.5
SET_SCREW_HEAD_DIA = 7
SET_SCREW_HEAD_DEPTH = 2
FRAME_WIDTH = 60
FRAME_THICKNESS = 8
FRAME_HEIGHT = OUTER_RADIUS * 2
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_SPACING = 40
CHAMFER_SIZE = 1
SLOT_WIDTH = 10
SLOT_HEIGHT = 5
SLOT_DEPTH = 8

clamp = s3d.revolve("Clamp", [(INNER_RADIUS, FRAME_HEIGHT / 2), (OUTER_RADIUS, FRAME_HEIGHT / 2), (OUTER_RADIUS, FRAME_HEIGHT / 2 + CLAMP_THICKNESS), (INNER_RADIUS + LIP_THICKNESS, FRAME_HEIGHT / 2 + CLAMP_THICKNESS), (INNER_RADIUS + LIP_THICKNESS, FRAME_HEIGHT / 2 + CLAMP_THICKNESS + LIP_HEIGHT), (INNER_RADIUS, FRAME_HEIGHT / 2 + CLAMP_THICKNESS + LIP_HEIGHT)])
frame = s3d.at(s3d.box("Frame", FRAME_WIDTH, FRAME_THICKNESS, FRAME_HEIGHT), x=OUTER_RADIUS + FRAME_THICKNESS / 2)
clamp = s3d.join(clamp, frame)
screw_x = INNER_RADIUS + LIP_THICKNESS / 2
thread_depth = LIP_HEIGHT + CLAMP_THICKNESS + 5
thread = s3d.at(s3d.cylinder("Thread cutter", SET_SCREW_THREAD_DIA, thread_depth), x=screw_x, z=FRAME_HEIGHT / 2 - thread_depth / 2)
clamp = s3d.cut(clamp, thread)
head = s3d.at(s3d.cylinder("Head cutter", SET_SCREW_HEAD_DIA, SET_SCREW_HEAD_DEPTH), x=screw_x, z=FRAME_HEIGHT / 2 - SET_SCREW_HEAD_DEPTH / 2)
clamp = s3d.cut(clamp, head)
clamp = s3d.chamfer(clamp, CHAMFER_SIZE, edges="side")
mount_tool = s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIA, FRAME_WIDTH + 2 * FRAME_THICKNESS)
mount_frames = [s3d.Frame((OUTER_RADIUS + FRAME_THICKNESS / 2, 0, FRAME_HEIGHT / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((OUTER_RADIUS + FRAME_THICKNESS / 2, 0, FRAME_HEIGHT / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0))]
mount_tools = s3d.at(mount_tool, on=mount_frames)
clamp = s3d.cut(clamp, mount_tools)