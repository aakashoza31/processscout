import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
HEIGHT = 40.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
GEAR_TEETH = 12
GEAR_PITCH_DIAMETER = 20.0
TOOTH_HEIGHT = 2.0
TOOTH_WIDTH = 2.0
GEAR_THICKNESS = 5.0
GEAR_BASE_OFFSET = WALL_THICKNESS
LATCH_WIDTH = 10.0
LATCH_THICKNESS = 4.0
LATCH_HEIGHT = 8.0
LATCH_OFFSET_ANGLE = 45.0

housing = s3d.cylinder("Housing", 2 * (OUTER_RADIUS + WALL_THICKNESS), HEIGHT)
s3d.hole(housing, 2 * OUTER_RADIUS, depth=HEIGHT - WALL_THICKNESS + WALL_THICKNESS / 1000)
gear_radius = GEAR_PITCH_DIAMETER / 2
gear_hub_radius = gear_radius - TOOTH_HEIGHT
gear = s3d.at(s3d.cylinder("Gear", 2 * gear_hub_radius, GEAR_THICKNESS), z=GEAR_BASE_OFFSET - WALL_THICKNESS / 1000)
tooth = s3d.box("Gear tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TEETH, gear_radius), z=GEAR_BASE_OFFSET - WALL_THICKNESS / 1000)
s3d.join(gear, teeth)
latch = s3d.at(s3d.box("Latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_HEIGHT), x=OUTER_RADIUS + LATCH_THICKNESS / 2)
extra = s3d.transform(s3d.copy(latch), rz=LATCH_OFFSET_ANGLE + 180)
s3d.join(latch, extra)
s3d.chamfer(latch, CHAMFER_SIZE)
s3d.join(housing, gear, latch)