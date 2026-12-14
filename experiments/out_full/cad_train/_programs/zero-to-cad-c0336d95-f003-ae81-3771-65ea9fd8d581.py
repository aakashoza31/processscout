import sand3d as s3d

GEAR_RADIUS = 40.0
GEAR_THICKNESS = 15.0
CENTRAL_POCKET_WIDTH = 30.0
CENTRAL_POCKET_DEPTH = 8.0
TOOTH_HEIGHT = 5.0
TOOTH_WIDTH_BOTTOM = 6.0
TOOTH_WIDTH_TOP = 12.0
NUM_TEETH = 22
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0

gear = s3d.cylinder("Gear", GEAR_RADIUS * 2, GEAR_THICKNESS)
tooth_cutter = s3d.extrude("tooth cutter", s3d.poly([(0, -TOOTH_WIDTH_BOTTOM / 2), (TOOTH_HEIGHT, -TOOTH_WIDTH_TOP / 2), (TOOTH_HEIGHT, TOOTH_WIDTH_TOP / 2), (0, TOOTH_WIDTH_BOTTOM / 2)]), GEAR_THICKNESS + GEAR_THICKNESS / 5)
tooth_cutter = s3d.at(tooth_cutter, z=-GEAR_THICKNESS / 10)
tooth_cutter = s3d.at(tooth_cutter, on=s3d.ring(NUM_TEETH, GEAR_RADIUS - TOOTH_HEIGHT))
gear = s3d.cut(gear, tooth_cutter)
s3d.pocket(gear, s3d.rect(CENTRAL_POCKET_WIDTH, CENTRAL_POCKET_WIDTH), depth=CENTRAL_POCKET_DEPTH, on=gear.face("bottom"))
s3d.hole(gear, HOLE_DIAMETER)
s3d.chamfer(gear, CHAMFER_DIST)