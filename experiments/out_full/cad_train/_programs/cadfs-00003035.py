import sand3d as s3d

WIDTH = 67.0
HEIGHT = 39.5
CORNER_RADIUS = 5.0
THICKNESS = 3.0
HOLE_RADIUS = 2.55

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
# Source coordinates are measured from the lower-left corner; translate them to the centred plate frame.
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-26.5, 0.0), (5.29, 10.0), (5.29, 0.0), (5.29, -10.0), (25.29, 10.0), (25.29, 0.0), (25.29, -10.0)])