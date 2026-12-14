import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 30.0
LENGTH = 100.0
WALL_THICKNESS = 5.0
RIB_WIDTH = 40.0
RIB_HEIGHT = 8.0
COUNTERSINK_ANGLE = 90.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_DEPTH = 4.0
COUNTER_HOLE_DIAMETER = 4.0
FILLET_RADIUS = 2.0

channel = s3d.box("Channel", OUTER_WIDTH, LENGTH, OUTER_HEIGHT)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.box("Channel cutter", inner_width, LENGTH + WALL_THICKNESS, inner_height), x=0, y=0, z=WALL_THICKNESS)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, LENGTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(channel, rib)
left_holes = [s3d.Frame((-OUTER_WIDTH / 2, -LENGTH / 4, OUTER_HEIGHT / 2), normal=(-1, 0, 0)), s3d.Frame((-OUTER_WIDTH / 2, LENGTH / 4, OUTER_HEIGHT / 2), normal=(-1, 0, 0))]
right_holes = [s3d.Frame((OUTER_WIDTH / 2, -LENGTH / 4, OUTER_HEIGHT / 2), normal=(1, 0, 0)), s3d.Frame((OUTER_WIDTH / 2, LENGTH / 4, OUTER_HEIGHT / 2), normal=(1, 0, 0))]
s3d.hole(channel, COUNTER_HOLE_DIAMETER, on=left_holes, depth=COUNTERSINK_DEPTH, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(channel, COUNTER_HOLE_DIAMETER, on=right_holes, depth=COUNTERSINK_DEPTH, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.fillet(channel, FILLET_RADIUS, edges="side")