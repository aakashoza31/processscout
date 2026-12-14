import sand3d as s3d

OUTER_DIA = 80.0
PLATE_THICKNESS = 4.0
FLANGE_WIDTH = 5.0
FLANGE_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 8.0
FILLET_RADIUS = 0.5

PLATE_RADIUS = OUTER_DIA / 2.0
TOTAL_RADIUS = PLATE_RADIUS + FLANGE_WIDTH
MAX_EXTENT = PLATE_RADIUS - HOLE_SPACING
COLS = int((2 * MAX_EXTENT) / HOLE_SPACING)

plate = s3d.cylinder("plate", OUTER_DIA, PLATE_THICKNESS)
flange_outer = s3d.cylinder("flange_outer", 2 * TOTAL_RADIUS, FLANGE_HEIGHT)
flange_inner = s3d.cylinder("flange_inner", OUTER_DIA, FLANGE_HEIGHT)
s3d.cut(flange_outer, flange_inner)
plate = s3d.join(plate, flange_outer)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.grid(COLS, COLS, HOLE_SPACING, HOLE_SPACING).move(x=-HOLE_SPACING / 2, y=-HOLE_SPACING / 2).move(z=FLANGE_HEIGHT))