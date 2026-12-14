import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
WEB_THICKNESS = 4.0
GROOVE_DEPTH = 5.0
BOLT_HOLE_DIAMETER = 5.0
EDGE_MARGIN = 8.0
CHAMFER_DISTANCE = 0.8

groove_width = (WIDTH - WEB_THICKNESS) / 2 - WALL_THICKNESS
groove_offset = WEB_THICKNESS / 2 + groove_width / 2
block = s3d.box("ParametricBlock", LENGTH, WIDTH, HEIGHT)
# Top and bottom grooves, running the full length of the block.
for y in (-groove_offset, groove_offset):
    top = s3d.at(s3d.box("top groove", LENGTH, groove_width, GROOVE_DEPTH), y=y, z=HEIGHT-GROOVE_DEPTH)
    bottom = s3d.at(s3d.box("bottom groove", LENGTH, groove_width, GROOVE_DEPTH), y=y, z=0)
    s3d.cut(block, top, bottom)
# Holes are normal to the broad Y faces, spaced along X.
s3d.hole(block, BOLT_HOLE_DIAMETER, on=[s3d.Frame((-LENGTH/2+EDGE_MARGIN, 0, HEIGHT/2), (0,1,0)), s3d.Frame((0, 0, HEIGHT/2), (0,1,0)), s3d.Frame((LENGTH/2-EDGE_MARGIN, 0, HEIGHT/2), (0,1,0))])
s3d.chamfer(block, CHAMFER_DISTANCE)