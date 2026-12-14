import sand3d as s3d
import math
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
GEAR_THICKNESS = 12.0
MOUNT_PLATE_THICKNESS = 4.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0
TOOTH_COUNT = 12
TOOTH_DEPTH = 4.0
TOOTH_ANGLE_FACTOR = 0.6
CHAMFER_DISTANCE = 0.5
TOOTH_ANGLE_DEG = 360.0 / TOOTH_COUNT * TOOTH_ANGLE_FACTOR
TOOTH_WIDTH = 2 * (INNER_RADIUS + TOOTH_DEPTH / 2.0) * math.tan(math.radians(TOOTH_ANGLE_DEG / 2.0))
gear = s3d.cylinder("Gear body", OUTER_RADIUS * 2, GEAR_THICKNESS)
s3d.hole(gear, INNER_RADIUS * 2)
plate = s3d.at(s3d.cylinder("Mounting plate", INNER_RADIUS * 2, MOUNT_PLATE_THICKNESS), z=GEAR_THICKNESS / 2.0)
s3d.join(gear, plate)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, INNER_RADIUS + RIB_HEIGHT / 2.0))
s3d.join(gear, ribs)
teeth = s3d.at(s3d.box("Tooth", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS), on=s3d.ring(TOOTH_COUNT, INNER_RADIUS + TOOTH_DEPTH / 2.0))
s3d.join(gear, teeth)
s3d.chamfer(gear, CHAMFER_DISTANCE, angle=30)