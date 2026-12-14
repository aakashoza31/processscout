import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_HOLE_DIAMETER = 13.0
GROOVE_RADIUS = 40.0
GROOVE_DEPTH = 2.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_HOLE_DIAMETER = 4.0
TAB_HOLE_OFFSET = 5.0
FILLET_RADIUS = 0.5
TAB_CENTER_RADIUS = OUTER_RADIUS - TAB_LENGTH / 2

plate = s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")
s3d.hole(plate, INNER_HOLE_DIAMETER)
groove = s3d.cylinder("groove_tool", GROOVE_RADIUS * 2, PLATE_THICKNESS + GROOVE_DEPTH)
groove = s3d.at(groove, z=GROOVE_DEPTH)
s3d.cut(plate, groove)

tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(tab, TAB_HOLE_DIAMETER, on=[(0, -TAB_HOLE_OFFSET), (0, TAB_HOLE_OFFSET)])
tabs = s3d.at(tab, on=s3d.ring(4, TAB_CENTER_RADIUS))
s3d.join(plate, tabs)