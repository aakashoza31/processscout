import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 60.0
OUTER_HEIGHT = 10.0
WALL_THICKNESS = 2.0
PAD_LENGTH = 40.0
PAD_WIDTH = 30.0
PAD_DEPTH = 1.5
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0

tray = s3d.extrude("Tray", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=FILLET_RADIUS), OUTER_HEIGHT)
cavity = s3d.extrude("Cavity", s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, r=FILLET_RADIUS), OUTER_HEIGHT, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(tray, cavity)
rib_length = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_x = OUTER_LENGTH / 2 - WALL_THICKNESS - RIB_SPACING
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=[s3d.Frame((-rib_x, 0, WALL_THICKNESS)), s3d.Frame((rib_x, 0, WALL_THICKNESS))])
s3d.join(tray, ribs)
s3d.pocket(tray, s3d.rect(PAD_LENGTH, PAD_WIDTH), depth=PAD_DEPTH, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.hole(tray, HOLE_DIAMETER, depth=OUTER_HEIGHT, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y).move(z=OUTER_HEIGHT))