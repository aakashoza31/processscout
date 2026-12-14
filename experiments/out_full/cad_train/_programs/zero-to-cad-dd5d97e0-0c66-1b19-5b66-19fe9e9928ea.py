import sand3d as s3d
import math

PLATE_LENGTH = 90.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 10.0
SLOT_SPACING = 20.0
NUM_SLOTS = 3
RIB_THICKNESS = 4.0
RIB_HEIGHT = 4.0
CHAMFER_DIST = 1.0
DRAFT_ANGLE = 2.0
INNER_MARGIN = 12.0

base = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS, taper=DRAFT_ANGLE)
s3d.pocket(base, s3d.rect(PLATE_LENGTH - 2 * INNER_MARGIN, PLATE_WIDTH - 2 * INNER_MARGIN), depth=PLATE_THICKNESS / 2)
slot_tool = s3d.extrude("SlotTool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3)
s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING).move(x=-SLOT_LENGTH / 2)))
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, PLATE_WIDTH - 2 * INNER_MARGIN), RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((-PLATE_LENGTH / 2 + INNER_MARGIN / 2, 0, PLATE_THICKNESS)), s3d.Frame((PLATE_LENGTH / 2 - INNER_MARGIN / 2, 0, PLATE_THICKNESS))])
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=89.0)
