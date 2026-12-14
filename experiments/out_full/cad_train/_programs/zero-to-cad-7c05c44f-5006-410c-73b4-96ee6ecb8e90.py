import sand3d as s3d
import math
HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 40.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0
NUM_SLOTS = 3
VENT_HOLE_DIA = 8.0
VENT_HOLE_DEPTH = 12.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_SPACING = 10.0
outer = s3d.box("Housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
inner = s3d.box("Interior cutter", HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS)
s3d.cut(outer, s3d.at(inner, z=WALL_THICKNESS))
slots = s3d.box("Slot cutter", SLOT_WIDTH, 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS)
slots = s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(y=HOUSING_WIDTH / 2), z=WALL_THICKNESS)
s3d.cut(outer, slots)
vent = s3d.cylinder("Vent cutter", VENT_HOLE_DIA, VENT_HOLE_DEPTH)
vent = s3d.at(vent, x=HOUSING_LENGTH / 4, y=0, z=HOUSING_HEIGHT - VENT_HOLE_DEPTH)
s3d.cut(outer, vent)
num_ribs = int((HOUSING_LENGTH - 2 * RIB_SPACING) // RIB_SPACING)
ribs = s3d.box("Rib", RIB_THICKNESS, HOUSING_WIDTH, RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=HOUSING_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
