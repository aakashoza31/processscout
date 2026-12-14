import sand3d as s3d
CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 8.0
SOCKET_HOLE_DIA = 4.0
MOUNT_HOLE_DIA = 3.0
MOUNT_SPACING_X = 30.0
MOUNT_SPACING_Y = 15.0
FILLET_RADIUS = 1.2
CHAMFER_SIZE = 0.8

case = s3d.extrude("Case", s3d.rect(CASE_LENGTH, CASE_WIDTH, r=FILLET_RADIUS), CASE_HEIGHT)
inner = s3d.extrude("inner", s3d.rect(CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS), CASE_HEIGHT + 2 * WALL_THICKNESS, both=True)
inner = s3d.at(inner, z=CASE_HEIGHT / 2)
s3d.cut(case, inner)
hole_frames = s3d.grid(2, 2, MOUNT_SPACING_X, 0).move(y=CASE_WIDTH / 2, z=CASE_HEIGHT / 2 - MOUNT_SPACING_Y / 2).turn(rx=90)
back_frames = s3d.grid(2, 2, MOUNT_SPACING_X, 0).move(y=-CASE_WIDTH / 2, z=CASE_HEIGHT / 2 - MOUNT_SPACING_Y / 2).turn(rx=90)
s3d.hole(case, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + 1, on=hole_frames)
s3d.hole(case, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + 1, on=back_frames)
s3d.chamfer(case, CHAMFER_SIZE, edges="top")