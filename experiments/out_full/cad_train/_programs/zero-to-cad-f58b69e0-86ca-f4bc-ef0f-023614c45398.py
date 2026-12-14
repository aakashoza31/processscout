import sand3d as s3d
import math

HEX_FLAT = 40
LEVER_LENGTH = 90
POCKET_WIDTH = 30
POCKET_DEPTH = 12
CHAMFER_SIZE = 2
HOLE_DIAMETER = 5
COUNTERSINK_DIAMETER = 9
COUNTERSINK_ANGLE = 82
SLOT_WIDTH = 8
SLOT_HEIGHT = 4
SLOT_DEPTH = 6
SLOT_SPACING = 20

lever = s3d.extrude("Lever", s3d.polygon(6, HEX_FLAT), LEVER_LENGTH)
s3d.chamfer(lever, CHAMFER_SIZE, edges="side")
s3d.cut(lever, s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH, LEVER_LENGTH * 2), z=-LEVER_LENGTH / 2))
slots = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH + CHAMFER_SIZE * 2, SLOT_HEIGHT), on=s3d.grid(int(LEVER_LENGTH / SLOT_SPACING), 1, SLOT_SPACING).move(y=HEX_FLAT / 2 * math.sin(math.radians(60)) - SLOT_DEPTH / 2, z=LEVER_LENGTH / 2))
s3d.cut(lever, slots)