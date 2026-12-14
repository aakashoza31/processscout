import sand3d as s3d
import math
SUN_OUTER_RADIUS = 25.0
SUN_THICKNESS = 12.0
PLANET_BASE_RADIUS = 12.0
PLANET_OUTER_RADIUS = 15.0
PLANET_THICKNESS = 10.0
PLANET_TOOTH_WIDTH = 2.5
PLANET_TOOTH_HEIGHT = 2.0
CENTRAL_BORE_DIAMETER = 12.0
PATTERN_SLOT_WIDTH = 2.0
PATTERN_SLOT_LENGTH = 6.0
CHAMFER_DISTANCE = 0.5
CARRIER_RADIUS = SUN_OUTER_RADIUS + PLANET_OUTER_RADIUS + 6.0
PLANET_OFFSET = SUN_OUTER_RADIUS + PLANET_OUTER_RADIUS + 3.0
PLANET_TOOTH_COUNT = int((2 * math.pi * PLANET_OUTER_RADIUS) / (PLANET_TOOTH_WIDTH * 2))
carrier = s3d.cylinder('Carrier', CARRIER_RADIUS * 2, SUN_THICKNESS)

def planet_pocket():
    gear = s3d.cylinder('Planet cutter', PLANET_BASE_RADIUS * 2, PLANET_THICKNESS)
    teeth = s3d.at(s3d.box('Planet tooth', PLANET_TOOTH_WIDTH, PLANET_TOOTH_HEIGHT, PLANET_THICKNESS), on=s3d.ring(PLANET_TOOTH_COUNT, PLANET_OUTER_RADIUS))
    s3d.join(gear, teeth)
    slot = s3d.box('Planet slot', PATTERN_SLOT_LENGTH, PATTERN_SLOT_WIDTH, PLANET_THICKNESS)
    s3d.cut(gear, slot)
    return gear
pocket_tool = planet_pocket()
pockets = s3d.at(pocket_tool, on=s3d.ring(4, PLANET_OFFSET))
s3d.cut(carrier, pockets)
s3d.hole(carrier, CENTRAL_BORE_DIAMETER)
