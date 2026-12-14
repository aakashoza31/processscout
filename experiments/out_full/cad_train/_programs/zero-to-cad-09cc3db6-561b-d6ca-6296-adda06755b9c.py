import sand3d as s3d

KNOB_WIDTH = 80.0
KNOB_DEPTH = 40.0
KNOB_THICKNESS = 12.0
WALL_THICKNESS = 1.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 20.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 100.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 20.0

part = s3d.extrude("knob", s3d.rect(KNOB_WIDTH, KNOB_DEPTH, r=FILLET_RADIUS), KNOB_THICKNESS)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top", angle=45)
side = s3d.Frame((0, KNOB_DEPTH / 2, KNOB_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=WALL_THICKNESS, on=side)
slot_a = s3d.extrude("diagonal_slot_a", s3d.rect(SLOT_WIDTH, SLOT_LENGTH + 2 * WALL_THICKNESS), KNOB_THICKNESS / 2)
slot_a = s3d.at(slot_a, z=KNOB_THICKNESS / 2, rz=45)
s3d.cut(part, slot_a)
slot_b = s3d.extrude("diagonal_slot_b", s3d.rect(SLOT_WIDTH, SLOT_LENGTH + 2 * WALL_THICKNESS), KNOB_THICKNESS / 2)
slot_b = s3d.at(slot_b, z=KNOB_THICKNESS / 2, rz=-45)
s3d.cut(part, slot_b)
hole_frames = [s3d.Frame((0, -HOLE_OFFSET, KNOB_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, HOLE_OFFSET, KNOB_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames, depth=KNOB_WIDTH + 2 * WALL_THICKNESS)
