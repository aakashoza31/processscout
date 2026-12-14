import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 2.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 3.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 30.0
HOLE_EDGE_OFFSET = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(1, 2, 0, PLATE_WIDTH / 2))
ribs = s3d.at(ribs, z=PLATE_THICKNESS)
s3d.join(plate, ribs)
pocket_tool = s3d.at(s3d.box("pocket_tool", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + 2.0), z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(plate, pocket_tool)
slot_center_x = PLATE_LENGTH / 2 - SLOT_LENGTH / 2 - HOLE_EDGE_OFFSET
slot_tool = s3d.box("slot_tool", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + 2.0)
slots = s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * slot_center_x), z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(plate, slots)
hole_frames = s3d.grid(3, 1, HOLE_SPACING).move(z=PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")