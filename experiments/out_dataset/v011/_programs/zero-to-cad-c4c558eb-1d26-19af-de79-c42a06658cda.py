import sand3d as s3d

WHEEL_RADIUS = 40.0
WHEEL_THICKNESS = 15.0
TOOTH_WIDTH = 6.0
TOOTH_HEIGHT = 4.0
HELIX_TURNS = 4
HELIX_ANGLE = 360 * HELIX_TURNS
CHAMFER_DIST = 0.5
CENTRAL_HOLE_D = 10.0
OFFSET_ANGLE = 180 / HELIX_TURNS

wheel = s3d.cylinder("Wheel", WHEEL_RADIUS * 2, WHEEL_THICKNESS)
s3d.hole(wheel, CENTRAL_HOLE_D)
path = s3d.helix(WHEEL_RADIUS * 2, WHEEL_THICKNESS / HELIX_TURNS, WHEEL_THICKNESS)
ridge = s3d.sweep("HelicalRidge", s3d.rect(TOOTH_WIDTH, CHAMFER_DIST), path)
s3d.join(wheel, ridge, s3d.transform(s3d.copy(ridge), rz=OFFSET_ANGLE))