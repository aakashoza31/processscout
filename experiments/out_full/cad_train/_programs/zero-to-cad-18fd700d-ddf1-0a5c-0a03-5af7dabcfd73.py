import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 80.0
FLANGE_THICKNESS = 8.0
EDGE_FILLET = 0.8
CHAMFER_DISTANCE = 1.0
BOLT_CLEARANCE = 2.5
PATTERN_SPACING = 25.0
PATTERN_ROWS = 3
PATTERN_COLS = 3
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0

flange = s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, chamfer=CHAMFER_DISTANCE), FLANGE_THICKNESS)
s3d.fillet(flange, EDGE_FILLET, edges="top bottom")
horizontal_rib = s3d.at(s3d.box("HorizontalRib", FLANGE_WIDTH - 20.0, RIB_THICKNESS, RIB_HEIGHT), z=FLANGE_THICKNESS)
vertical_rib = s3d.at(s3d.box("VerticalRib", RIB_THICKNESS, FLANGE_HEIGHT - 20.0, RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, horizontal_rib, vertical_rib)
holes = s3d.grid(PATTERN_COLS, 1, PATTERN_SPACING, on=None)
# Three rows: the middle row is offset by half a pitch, as in the staggered pattern.
s3d.hole(flange, BOLT_CLEARANCE, on=s3d.grid(3, 3, PATTERN_SPACING, PATTERN_SPACING, stagger=True))