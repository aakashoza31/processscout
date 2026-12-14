import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FRONT_CUTOUT_WIDTH = 60.0
FRONT_CUTOUT_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
RIB_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
SIDE_FILLET_RADIUS = 0.5
FRONT_CHAMFER = 0.8

shell = s3d.box("Enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.box("Interior", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + 4 * WALL_THICKNESS)
shell = s3d.cut(shell, s3d.at(cavity, z=-2 * WALL_THICKNESS))
opening = s3d.box("Front opening", OUTER_HEIGHT + 3 * WALL_THICKNESS, FRONT_CUTOUT_WIDTH, FRONT_CUTOUT_HEIGHT)
shell = s3d.cut(shell, s3d.at(opening, x=OUTER_LENGTH / 2 - (OUTER_HEIGHT - WALL_THICKNESS) / 2, z=(OUTER_HEIGHT - FRONT_CUTOUT_HEIGHT) / 2))
rib = s3d.box("Internal rib", OUTER_WIDTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, x=-RIB_SPACING, z=WALL_THICKNESS)
ribs = s3d.join(ribs, s3d.at(s3d.copy(rib), x=0, z=WALL_THICKNESS), s3d.at(s3d.copy(rib), x=RIB_SPACING, z=WALL_THICKNESS))
s3d.join(shell, ribs)
s3d.chamfer(shell, FRONT_CHAMFER, edges="top", angle=30)