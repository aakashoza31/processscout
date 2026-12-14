import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 5.0
POLAR_HOLE_COUNT = 8
POLAR_RADIUS = 30.0
CHAMFER_SIZE = 0.75

plate_profile = s3d.poly([(-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - CORNER_RADIUS), s3d.arc(center=(0, PLATE_HEIGHT / 2 - CORNER_RADIUS + CORNER_RADIUS / 2), r=math.sqrt((PLATE_WIDTH / 2) ** 2 + (CORNER_RADIUS / 2) ** 2), start=math.degrees(math.atan2(-CORNER_RADIUS / 2, PLATE_WIDTH / 2)), end=180 - math.degrees(math.atan2(-CORNER_RADIUS / 2, PLATE_WIDTH / 2)))])
plate = s3d.extrude("plate", plate_profile, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.fillet(plate, CHAMFER_SIZE / 2, edges="all")
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_SIZE, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(POLAR_HOLE_COUNT, POLAR_RADIUS))