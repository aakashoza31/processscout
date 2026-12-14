import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_WIDTH = 20.0
KEYWAY_DEPTH = 4.0
KEYWAY_OFFSET = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_MARGIN = 15.0
CHAMFER_DISTANCE = 0.8

rail = s3d.box("Rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
side = rail.face("side")
s3d.pocket(rail, s3d.rect(RAIL_LENGTH, RAIL_HEIGHT - 2 * KEYWAY_OFFSET), depth=KEYWAY_DEPTH, on=side.move(y=RAIL_LENGTH / 2))
hole_frames = s3d.grid(1, 5, 0, HOLE_SPACING, on=side).move(y=RAIL_LENGTH / 2)
s3d.hole(rail, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(rail, CHAMFER_DISTANCE, edges="side")