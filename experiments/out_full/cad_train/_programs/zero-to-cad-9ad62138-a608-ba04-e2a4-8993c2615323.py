import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 80.0
COVER_THICKNESS = 4.0
WALL_THICKNESS = 1.0
LIP_HEIGHT = 3.0
OVAL_WIDTH = 6.0
OVAL_HEIGHT = 3.0
PITCH_X = 12.0
PITCH_Y = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET = 10.0
CHAMFER_SIZE = 0.5
TOTAL_THICKNESS = COVER_THICKNESS + LIP_HEIGHT

shell = s3d.box("cover", COVER_WIDTH, COVER_HEIGHT, COVER_THICKNESS)
s3d.cut(shell, s3d.at(s3d.box("cavity", COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS, COVER_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
lip = s3d.extrude("lip", s3d.rect(COVER_WIDTH, COVER_HEIGHT), LIP_HEIGHT)
lip = s3d.at(lip, z=COVER_THICKNESS)
s3d.cut(lip, s3d.at(s3d.box("lip opening", COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS, LIP_HEIGHT + 1), z=COVER_THICKNESS - 0.5))
s3d.join(shell, lip)
s3d.chamfer(shell, CHAMFER_SIZE, edges="side")
vent_grid = s3d.grid(6, 6, PITCH_X, PITCH_Y).move(y=0, x=0) # centered 6-by-6 array
# The source array begins at -33.5 on each axis; grid is centered, so shift it by 3.5.
vent_grid = vent_grid.move(x=3.5, y=3.5)
vent = s3d.extrude("vent cutter", s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), TOTAL_THICKNESS + 2 * WALL_THICKNESS)
vent = s3d.at(vent, z=-WALL_THICKNESS)
s3d.cut(shell, s3d.at(vent, on=vent_grid))
mount_grid = s3d.grid(2, 2, COVER_WIDTH - 2 * MOUNT_OFFSET, COVER_HEIGHT - 2 * MOUNT_OFFSET)
s3d.hole(shell, MOUNT_HOLE_DIAMETER, on=mount_grid)