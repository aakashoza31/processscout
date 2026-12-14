import sand3d as s3d

WIDTH = 80
DEPTH = 50
BODY_THICKNESS = 4
PLATE_EXTENSION = 20
PLATE_THICKNESS = 3
HOLE_DIAMETER = 5
HOLE_CIRCLE_RADIUS = 30

plate_center_y = DEPTH / 2 - PLATE_EXTENSION / 2
plate_start_y = DEPTH / 2 - PLATE_EXTENSION
section = s3d.poly([(-DEPTH / 2, 0), (DEPTH / 2, 0), (DEPTH / 2, BODY_THICKNESS + PLATE_THICKNESS), (plate_start_y, BODY_THICKNESS + PLATE_THICKNESS), (plate_start_y, BODY_THICKNESS), (-DEPTH / 2, BODY_THICKNESS)])
frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
body = s3d.extrude("stepped_plate", section, WIDTH, both=True, on=frame)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_CIRCLE_RADIUS, plate_center_y))