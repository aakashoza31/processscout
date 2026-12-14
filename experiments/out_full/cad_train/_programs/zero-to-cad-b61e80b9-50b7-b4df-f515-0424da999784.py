import sand3d as s3d
import math

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
BRACKET_THICKNESS = 10.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 15.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
CHAMFER_SIZE = 1.0

base_area = BRACKET_WIDTH * BRACKET_HEIGHT - SLOT_WIDTH * SLOT_HEIGHT
base_centroid_x = (-SLOT_WIDTH * SLOT_HEIGHT * (BRACKET_WIDTH / 2 - SLOT_WIDTH / 2)) / base_area
base_centroid_y = (-SLOT_WIDTH * SLOT_HEIGHT * (BRACKET_HEIGHT / 2 - SLOT_HEIGHT / 2)) / base_area
hole_area = math.pi * (MOUNT_HOLE_DIAMETER / 2) ** 2
remaining_area = base_area - 2 * hole_area
boss_x = (base_area * base_centroid_x) / remaining_area
boss_y = (base_area * base_centroid_y) / remaining_area

plate = s3d.extrude("SensorBracket", s3d.poly([(-BRACKET_WIDTH/2, -BRACKET_HEIGHT/2), (BRACKET_WIDTH/2, -BRACKET_HEIGHT/2), (BRACKET_WIDTH/2, BRACKET_HEIGHT/2-SLOT_HEIGHT), (BRACKET_WIDTH/2-SLOT_WIDTH, BRACKET_HEIGHT/2-SLOT_HEIGHT), (BRACKET_WIDTH/2-SLOT_WIDTH, BRACKET_HEIGHT/2), (-BRACKET_WIDTH/2, BRACKET_HEIGHT/2)], chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, y=boss_y, z=BRACKET_THICKNESS)
s3d.join(plate, boss)