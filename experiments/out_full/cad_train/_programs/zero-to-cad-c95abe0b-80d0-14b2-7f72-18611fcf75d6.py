import sand3d as s3d

BLOCK_SIZE = 80.0
BLOCK_THICKNESS = 12.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
HOLE_DIAMETER = 8.0
HOLE_CIRCLE_RADIUS = 30.0
HOLE_COUNT = 8
CORNER_CBORE_RADIUS = 3.0
CORNER_CBORE_OUTER = 6.0
CORNER_CBORE_DEPTH = 4.0
EDGE_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 1.0

plate = s3d.extrude("Base", s3d.rect(BLOCK_SIZE, BLOCK_SIZE, r=EDGE_FILLET_RADIUS), BLOCK_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
corner_spacing = (BLOCK_SIZE - 2 * CORNER_CBORE_DEPTH) / 2
s3d.hole(plate, CORNER_CBORE_RADIUS, on=[(-corner_spacing, -corner_spacing), (-corner_spacing, corner_spacing), (corner_spacing, -corner_spacing), (corner_spacing, corner_spacing)])
s3d.hole(plate, CORNER_CBORE_RADIUS, cbore=(CORNER_CBORE_OUTER, CORNER_CBORE_DEPTH), on=[(-corner_spacing, -corner_spacing), (-corner_spacing, corner_spacing), (corner_spacing, -corner_spacing), (corner_spacing, corner_spacing)])
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_CIRCLE_RADIUS, 0))