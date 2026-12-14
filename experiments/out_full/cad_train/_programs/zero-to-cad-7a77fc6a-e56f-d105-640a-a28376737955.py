import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 40.0
BASE_THICKNESS = 2.0
Z_LEG_HEIGHT = 10.0
Z_LEG_WIDTH = 8.0
Z_CROSS_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Spacer", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), BASE_THICKNESS)
first_leg = s3d.at(s3d.extrude("First leg", s3d.rect(Z_LEG_WIDTH, Z_LEG_HEIGHT), Z_CROSS_THICKNESS), x=-PLATE_WIDTH / 2 + Z_LEG_WIDTH / 2, y=-PLATE_DEPTH / 2 + Z_LEG_WIDTH / 2, z=BASE_THICKNESS)
second_leg = s3d.at(s3d.extrude("Second leg", s3d.rect(Z_LEG_WIDTH, Z_LEG_HEIGHT), Z_CROSS_THICKNESS), x=PLATE_WIDTH / 2 - Z_LEG_WIDTH / 2, y=-PLATE_DEPTH / 2 + Z_LEG_WIDTH / 2, z=BASE_THICKNESS + Z_CROSS_THICKNESS)
cross_bar = s3d.at(s3d.extrude("Cross bar", s3d.rect(PLATE_WIDTH - 2 * Z_LEG_WIDTH, Z_CROSS_THICKNESS), Z_CROSS_THICKNESS), y=-PLATE_DEPTH / 2 + Z_LEG_WIDTH / 2 + Z_LEG_HEIGHT / 2, z=BASE_THICKNESS + Z_CROSS_THICKNESS / 2)
s3d.join(base, first_leg, second_leg, cross_bar)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")