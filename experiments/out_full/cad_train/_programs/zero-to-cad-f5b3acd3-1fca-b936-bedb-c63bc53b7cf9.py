import sand3d as s3d
PLATE_SIZE = 80.0
ARM_WIDTH = 20.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 3.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 2.0
HOLE_SPACING = 15.0
HOLE_ROWS = 4
HOLE_COLUMNS = 4
half_size = PLATE_SIZE / 2
half_arm = ARM_WIDTH / 2
boss_clearance_radius = BOSS_RADIUS + HOLE_DIAMETER / 2
profile = [(-half_size, -half_arm + CHAMFER_DISTANCE), (-half_size + CHAMFER_DISTANCE, -half_arm), (-half_arm - CHAMFER_DISTANCE, -half_arm), (-half_arm, -half_arm - CHAMFER_DISTANCE), (-half_arm, -half_size + CHAMFER_DISTANCE), (-half_arm + CHAMFER_DISTANCE, -half_size), (half_arm - CHAMFER_DISTANCE, -half_size), (half_arm, -half_size + CHAMFER_DISTANCE), (half_arm, -half_arm - CHAMFER_DISTANCE), (half_arm + CHAMFER_DISTANCE, -half_arm), (half_size - CHAMFER_DISTANCE, -half_arm), (half_size, -half_arm + CHAMFER_DISTANCE), (half_size, half_arm - CHAMFER_DISTANCE), (half_size - CHAMFER_DISTANCE, half_arm), (half_arm + CHAMFER_DISTANCE, half_arm), (half_arm, half_arm + CHAMFER_DISTANCE), (half_arm, half_size - CHAMFER_DISTANCE), (half_arm - CHAMFER_DISTANCE, half_size), (-half_arm + CHAMFER_DISTANCE, half_size), (-half_arm, half_size - CHAMFER_DISTANCE), (-half_arm, half_arm + CHAMFER_DISTANCE), (-half_arm - CHAMFER_DISTANCE, half_arm), (-half_size + CHAMFER_DISTANCE, half_arm), (-half_size, half_arm - CHAMFER_DISTANCE)]
plate = s3d.extrude("CrossPlate", s3d.poly(profile), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))