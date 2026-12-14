import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 8.0
WALL_THICKNESS = 2.0
EXTRUDE_DEPTH = 30.0
HOLE_DIAMETER = 4.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 5.0
HOLE_MARGIN = 15.0
POCKET_HEIGHT = LEG_LENGTH * 0.4
POCKET_DEPTH = WALL_THICKNESS
POCKET_WIDTH = LEG_THICKNESS - 2 * WALL_THICKNESS

body = s3d.extrude("L angle", s3d.poly([(-LEG_WIDTH / 2, 0), (LEG_WIDTH / 2, 0), (LEG_WIDTH / 2, LEG_THICKNESS), (-LEG_WIDTH / 2 + WALL_THICKNESS, LEG_THICKNESS), (-LEG_WIDTH / 2 + WALL_THICKNESS, LEG_LENGTH), (-LEG_WIDTH / 2, LEG_LENGTH)]), EXTRUDE_DEPTH)
body = s3d.transform(body, y=-LEG_LENGTH / 2)

# Holes enter through the outer face of the horizontal leg.
horizontal_x = -LEG_WIDTH / 2 + HOLE_MARGIN
horizontal_holes = [s3d.Frame((horizontal_x, -LEG_LENGTH / 2, z), normal=(0, -1, 0)) for z in (EXTRUDE_DEPTH / 2, EXTRUDE_DEPTH - HOLE_MARGIN)]
body = s3d.hole(body, HOLE_DIAMETER, on=horizontal_holes, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))

# Holes pass through the outside face of the upright leg.
vertical_y = LEG_LENGTH / 2 - HOLE_MARGIN - LEG_LENGTH / 2
vertical_holes = [s3d.Frame((-LEG_WIDTH / 2, vertical_y, z), normal=(-1, 0, 0)) for z in (EXTRUDE_DEPTH / 2, EXTRUDE_DEPTH - HOLE_MARGIN)]
body = s3d.hole(body, HOLE_DIAMETER, on=vertical_holes)

# Recess on the inner side of the upright leg.
pocket = s3d.at(s3d.box("pocket tool", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=-LEG_WIDTH / 2 + WALL_THICKNESS - POCKET_DEPTH / 2, y=0, z=(EXTRUDE_DEPTH - POCKET_HEIGHT) / 2)
body = s3d.cut(body, pocket)