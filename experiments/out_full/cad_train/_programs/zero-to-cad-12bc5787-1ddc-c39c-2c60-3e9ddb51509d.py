import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 0.5
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_GRID_SPACING_X = 20.0
HOLE_GRID_SPACING_Y = 20.0
CHAMFER_DIST = 0.5

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DIST), PLATE_THICKNESS), z=0)
rib_pitch = RIB_THICKNESS + RIB_SPACING
rib_count_x = int((PLATE_WIDTH - RIB_THICKNESS) // rib_pitch) + 1
rib_count_y = int((PLATE_HEIGHT - RIB_THICKNESS) // rib_pitch) + 1
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_THICKNESS, chamfer=CHAMFER_DIST), RIB_HEIGHT + PLATE_THICKNESS / 100.0), z=-PLATE_THICKNESS / 100.0, on=s3d.grid(rib_count_x, rib_count_y, rib_pitch, rib_pitch))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER + HOLE_CLEARANCE, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_GRID_SPACING_X, HOLE_GRID_SPACING_Y))