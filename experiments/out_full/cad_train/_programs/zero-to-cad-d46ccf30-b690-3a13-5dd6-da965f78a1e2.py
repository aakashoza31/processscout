import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
LENGTH = 100.0
WALL_THICKNESS = 5.0
BORE_DIAMETER = 30.0
TAP_DIAMETER = 22.0
TAP_DEPTH = 30.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_SPACING = 15.0
NUM_VENT_SLOTS = 4
REAR_FILLET_RADIUS = 3.0
CHAMFER_SIZE = 2.0
SPACING = (LENGTH - 2 * VENT_SLOT_SPACING) / (NUM_VENT_SLOTS - 1)
SLOT_CENTER_X = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
SLOT_DEPTH = WALL_THICKNESS * 2
housing = s3d.cylinder("Housing", OUTER_DIAMETER, LENGTH)
s3d.hole(housing, BORE_DIAMETER)
slots = s3d.box("Vent slot", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, SLOT_DEPTH)
slots = s3d.at(slots, x=SLOT_CENTER_X, z=VENT_SLOT_SPACING - SLOT_DEPTH / 2)
s3d.cut(housing, slots, s3d.at(s3d.copy(slots), z=SPACING), s3d.at(s3d.copy(slots), z=2 * SPACING), s3d.at(s3d.copy(slots), z=3 * SPACING))
s3d.fillet(housing, REAR_FILLET_RADIUS, edges="bottom")
s3d.chamfer(housing, CHAMFER_SIZE, angle=2.0)