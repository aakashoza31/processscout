import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
CLIP_LENGTH = 50.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 6.0
TAB_DEPTH = 8.0

body = s3d.cylinder("Clip", OUTER_DIAMETER, CLIP_LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
s3d.tube("temporary", OUTER_DIAMETER - 2 * WALL_THICKNESS, 0, 1)
cavity = s3d.cylinder("Cavity cutter", OUTER_DIAMETER - 2 * WALL_THICKNESS, CLIP_LENGTH - WALL_THICKNESS + WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.tube("Groove", OUTER_DIAMETER + 2 * WALL_THICKNESS, OUTER_DIAMETER - 2 * GROOVE_DEPTH, CLIP_LENGTH + 2 * WALL_THICKNESS)
s3d.at(groove, z=-WALL_THICKNESS)
s3d.cut(body, groove)
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
s3d.at(tab, y=OUTER_DIAMETER / 2, z=CLIP_LENGTH)
s3d.join(body, tab)