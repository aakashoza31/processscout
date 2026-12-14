import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
LENGTH = 60.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_SPACING_ANGLE = 30.0
HOLE_DIAMETER = 20.0
CHAMFER_DISTANCE = 1.0

body = s3d.cylinder("Shell", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity cutter", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, 0, LENGTH), normal=(0, 0, -1)))
slot = s3d.box("Slot cutter", WALL_THICKNESS + FILLET_RADIUS + CHAMFER_DISTANCE + 0.2, SLOT_WIDTH, SLOT_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(12, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
s3d.cut(body, slots)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
s3d.fillet(body, FILLET_RADIUS, edges="top")