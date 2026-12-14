import sand3d as s3d

HOLE_RADIUS = 10.9855
HOLE_SPACING = 30.48
PLATE_THICKNESS = 25.4

# Hexagonal plate outline points in millimetres, rounded to 0.01 from the source coordinates.
HEX_OUTLINE = [(27.93, 43.51), (53.52, -3.51), (25.59, -49.18), (-27.93, -47.83), (-53.52, -0.81), (-25.59, 44.87)]

plate = s3d.extrude("HexagonalPlate", s3d.poly(HEX_OUTLINE), PLATE_THICKNESS, on=s3d.Frame((0, 2.1585, 0)))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(3, 1, HOLE_SPACING).move(y=2.1585))