import sand3d as s3d
OUTER_DIAMETER = 80.0
CAP_THICKNESS = 10.0
WALL_THICKNESS = 3.0
CAVITY_DEPTH = CAP_THICKNESS - WALL_THICKNESS
RIB_WIDTH = 2.0
RIB_THICKNESS = WALL_THICKNESS - 0.5
RIB_SPACING = 8.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 4.0
HOLE_ROWS = 4
HOLE_COLS = 5
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
CHAMFER_SIZE = 0.8
INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
RIB_SPAN = INNER_DIAMETER - 2 * RIB_SPACING
part = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_THICKNESS)
cavity = s3d.cylinder("Cavity tool", INNER_DIAMETER, CAVITY_DEPTH + WALL_THICKNESS - 2)
cavity = s3d.at(cavity, z=-1)
part = s3d.cut(part, cavity)
vertical_ribs = s3d.extrude("Vertical ribs", s3d.rect(RIB_WIDTH, RIB_SPAN), RIB_THICKNESS)
vertical_ribs = s3d.at(vertical_ribs, x=-RIB_SPACING/2, y=0, z=CAVITY_DEPTH-RIB_THICKNESS)
vertical_ribs2 = s3d.at(s3d.copy(vertical_ribs), x=RIB_SPACING)
horizontal_ribs = s3d.extrude("Horizontal ribs", s3d.rect(RIB_SPAN, RIB_WIDTH), RIB_THICKNESS)
horizontal_ribs = s3d.at(horizontal_ribs, x=0, y=-RIB_SPACING/2, z=CAVITY_DEPTH-RIB_THICKNESS)
horizontal_ribs2 = s3d.at(s3d.copy(horizontal_ribs), y=RIB_SPACING)
part = s3d.join(part, vertical_ribs, vertical_ribs2, horizontal_ribs, horizontal_ribs2)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=CAP_THICKNESS))