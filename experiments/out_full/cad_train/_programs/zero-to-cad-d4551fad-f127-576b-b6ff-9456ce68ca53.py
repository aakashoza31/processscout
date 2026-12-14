import sand3d as s3d
import math

BRACKET_LENGTH = 80
BRACKET_WIDTH = 50
BRACKET_THICKNESS = 8
WALL_THICKNESS = 2
RECESS_DEPTH = 4
RECESS_MARGIN = 5
SLOT_LENGTH = 30
SLOT_WIDTH = 6
SLOT_OFFSET = 12
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.6

pocket = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS)
s3d.pocket(pocket, s3d.rect(BRACKET_LENGTH - 2 * RECESS_MARGIN, BRACKET_WIDTH - 2 * RECESS_MARGIN), depth=RECESS_DEPTH)
slot_center_offset = -BRACKET_LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
s3d.cut(pocket, s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS), x=slot_center_offset), s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS), x=-slot_center_offset))
s3d.chamfer(pocket, CHAMFER_DIST, angle=20)
s3d.fillet(pocket, FILLET_RADIUS, edges="all")