import sand3d as s3d
import math

OUTER_RADIUS = 30
CAP_HEIGHT = 20
FLANGE_THICKNESS = 5
FLANGE_RADIUS = 40
GROOVE_DEPTH = 2
GROOVE_WIDTH = 4
BORE_DIAMETER = 12
PIN_HOLE_DIAMETER = 3
PIN_COUNT = 3
PIN_CIRCLE_RADIUS = 25
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 6
SLOT_LENGTH = 20
SLOT_SPACING = 30

cap = s3d.cylinder("cap", 2 * FLANGE_RADIUS, CAP_HEIGHT + FLANGE_THICKNESS)
recess = s3d.cylinder("central recess", 2 * OUTER_RADIUS, FLANGE_THICKNESS + CHAMFER_DISTANCE)
recess = s3d.at(recess, z=CAP_HEIGHT - CHAMFER_DISTANCE)
s3d.cut(cap, recess)
s3d.hole(cap, BORE_DIAMETER, depth=CAP_HEIGHT + FLANGE_THICKNESS)
pins = s3d.cylinder("pin holes", PIN_HOLE_DIAMETER, FLANGE_THICKNESS + 2 * CHAMFER_DISTANCE)
pins = s3d.at(pins, z=CAP_HEIGHT - FLANGE_THICKNESS - CHAMFER_DISTANCE)
s3d.cut(cap, s3d.at(pins, on=s3d.ring(PIN_COUNT, PIN_CIRCLE_RADIUS)))
slot = s3d.box("mounting slot", SLOT_LENGTH, SLOT_WIDTH, FLANGE_THICKNESS + 2 * CHAMFER_DISTANCE)
slot = s3d.at(slot, z=CAP_HEIGHT - FLANGE_THICKNESS - CHAMFER_DISTANCE)
slot_frames = [s3d.Frame((-SLOT_SPACING / 2, 0, 0)), s3d.Frame((0, 0, 0))]
s3d.cut(cap, s3d.at(slot, on=slot_frames))
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=20)
