import sand3d as s3d

WIDTH = 101.03
HEIGHT = 77.98
DEPTH = 101.6
FILLET_RADIUS = 6.35
CHAMFER_WIDTH = 5.08
HOLE_1_D = 30.8
HOLE_2_D = 18.12
HOLE_3_D = 20.88

body = s3d.box("ParametricBody", WIDTH, HEIGHT, DEPTH)
# Hole centres, expressed from the plate's centred XY origin; each tuple is x, y, diameter.
HOLES = [
    (-15.32, 14.18, HOLE_1_D),
    (3.92, -17.22, HOLE_2_D),
    (23.17, 19.75, HOLE_3_D),
]
for x, y, diameter in HOLES:
    s3d.hole(body, diameter, on=(x, y))
s3d.fillet(body, FILLET_RADIUS, edges="all")
s3d.chamfer(body, CHAMFER_WIDTH, edges="all")