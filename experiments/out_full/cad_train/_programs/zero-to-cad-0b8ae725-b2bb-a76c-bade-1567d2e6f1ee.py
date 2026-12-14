import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 4.0
BRACE_THICKNESS = 2.0
EDGE_MARGIN = 8.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * EDGE_MARGIN, PLATE_HEIGHT - 2 * EDGE_MARGIN))
brace = s3d.extrude("brace", s3d.poly([(-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2 + EDGE_MARGIN), (-PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - EDGE_MARGIN), (PLATE_WIDTH / 2, 0)]), BRACE_THICKNESS)
brace = s3d.at(brace, z=PLATE_THICKNESS)
s3d.join(base, brace)
s3d.fillet(base, FILLET_RADIUS, edges="side")