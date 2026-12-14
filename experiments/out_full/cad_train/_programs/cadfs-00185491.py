import sand3d as s3d

OUTER_RADIUS = 75.0
THICKNESS = 12.7
OUTER_CHAMFER = 0.5
TAPPED_HOLE_DIAMETER = 6.8
COUNTERBORE_HOLE_DIAMETER = 9.0
COUNTERBORE_DIAMETER = 14.25
COUNTERBORE_DEPTH = 8.0
DRILLED_HOLE_DIAMETER = 8.0

# Sketch coordinates for the five tapped through holes, in millimetres.
TAPPED_HOLE_LOCATIONS = [(0.0, 61.0), (58.0, 18.8), (-58.0, 18.8), (-35.8, -49.3), (35.8, -49.3)]
# Sketch coordinates for the six counterbored clearance holes, in millimetres.
COUNTERBORE_HOLE_LOCATIONS = [(0.0, 50.0), (-43.81, 25.88), (-44.82, -24.12), (-2.02, -50.0), (41.78, -25.88), (42.80, 24.12)]
# Sketch coordinates for the two larger drilled through holes, in millimetres.
DRILLED_HOLE_LOCATIONS = [(-51.01, 0.0), (48.99, 0.0)]

plate = s3d.cylinder("Flanged plate", OUTER_RADIUS * 2, THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top bottom", angle=30)
s3d.hole(plate, TAPPED_HOLE_DIAMETER, on=TAPPED_HOLE_LOCATIONS)
s3d.hole(plate, COUNTERBORE_HOLE_DIAMETER, on=COUNTERBORE_HOLE_LOCATIONS, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(plate, DRILLED_HOLE_DIAMETER, on=DRILLED_HOLE_LOCATIONS)