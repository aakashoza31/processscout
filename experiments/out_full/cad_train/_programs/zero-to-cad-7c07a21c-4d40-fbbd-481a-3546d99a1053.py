import sand3d as s3d

OUTER_RADIUS = 45
PLATE_THICKNESS = 8
HOLE_DIAMETER = 2
HOLE_PITCH = 20
GRID_ROWS = 4
GRID_COLS = 4
CHAMFER_SIZE = 0.8

plate = s3d.extrude("Plate", s3d.polygon(8, OUTER_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(GRID_COLS, GRID_ROWS, HOLE_PITCH, HOLE_PITCH))