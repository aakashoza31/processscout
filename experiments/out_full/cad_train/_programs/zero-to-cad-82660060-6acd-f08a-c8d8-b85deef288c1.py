import sand3d as s3d

R_INNER = 20.0
BASE_RADIUS = 40.0
TOOTH_HEIGHT = 5.0
H_BODY = 15.0
N_TEETH = 20
TOOTH_WIDTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLES_PER_ROW = 12
CHAMFER_SIZE = 1.0

gear = s3d.cylinder("Gear", 2 * BASE_RADIUS, H_BODY)
s3d.hole(gear, 2 * R_INNER)
s3d.chamfer(gear, CHAMFER_SIZE, edges="top bottom hole.rim", angle=30)
tooth_center_radius = BASE_RADIUS - TOOTH_HEIGHT / 2
tooth = s3d.extrude("tooth", s3d.rect(TOOTH_WIDTH, TOOTH_HEIGHT), H_BODY)
teeth = s3d.at(tooth, on=s3d.ring(N_TEETH, tooth_center_radius, start=90))
s3d.join(gear, teeth)
row_step = (BASE_RADIUS - R_INNER) / (HOLE_ROWS + 1)
hole_r = R_INNER + row_step
hole2_r = R_INNER + 2 * row_step
s3d.hole(gear, HOLE_DIAMETER, on=s3d.ring(HOLES_PER_ROW, hole_r))
s3d.hole(gear, HOLE_DIAMETER, on=s3d.ring(HOLES_PER_ROW, hole2_r))