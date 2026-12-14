import sand3d as s3d

OUTER_X = 80.0
OUTER_Y = 50.0
OUTER_Z = 30.0
WALL_THICKNESS = 2.5
OPEN_WIDTH = 70.0
OPEN_HEIGHT = 40.0
VENT_WIDTH = 5.0
VENT_HEIGHT = 20.0
VENT_SPACING = 12.0
VENT_ROWS = 3
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
EDGE_CHAMFER = 0.8

body = s3d.box("Enclosure", OUTER_X, OUTER_Y, OUTER_Z)
interior = s3d.box("Interior", OUTER_X - 2 * WALL_THICKNESS, OUTER_Y - 2 * WALL_THICKNESS, OUTER_Z + 4 * WALL_THICKNESS)
interior = s3d.at(interior, z=-WALL_THICKNESS * 2)
body = s3d.cut(body, interior)
vent = s3d.box("Vent cutter", OUTER_X + 4 * WALL_THICKNESS, VENT_WIDTH, VENT_HEIGHT)
vent = s3d.at(vent, z=(OUTER_Z - VENT_HEIGHT) / 2)
body = s3d.cut(body, s3d.at(vent, on=s3d.grid(1, VENT_ROWS, VENT_SPACING)))
hole_frames = [s3d.Frame((-MOUNT_HOLE_SPACING_X / 2, 0, 0), normal=(0, 1, 0)), s3d.Frame((MOUNT_HOLE_SPACING_X / 2, 0, 0), normal=(0, 1, 0)), s3d.Frame((-MOUNT_HOLE_SPACING_X / 2, 0, OUTER_Z), normal=(0, 1, 0)), s3d.Frame((MOUNT_HOLE_SPACING_X / 2, 0, OUTER_Z), normal=(0, 1, 0))]
s3d.hole(body, MOUNT_HOLE_DIA, depth=OUTER_Y + 4 * WALL_THICKNESS, on=hole_frames)
s3d.chamfer(body, EDGE_CHAMFER, angle=30)
