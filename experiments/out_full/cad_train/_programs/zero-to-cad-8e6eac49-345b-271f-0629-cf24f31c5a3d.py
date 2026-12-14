import sand3d as s3d
import math

FLANGE_OUTER_WIDTH = 80.0
FLANGE_OUTER_LENGTH = 80.0
FLANGE_THICKNESS = 5.0
WALL_HEIGHT = 20.0
DRAFT_ANGLE = 11.3
SLOT_WIDTH = 15.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 3.0
HOLE_SPACING_X = 50.0
HOLE_SPACING_Y = 50.0
RIB_WIDTH = 5.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 1.0

slope = math.tan(math.radians(DRAFT_ANGLE))
offset = FLANGE_THICKNESS * math.sqrt(1 + slope * slope)
top_width = FLANGE_OUTER_WIDTH - 2 * WALL_HEIGHT * slope
inner_bottom = FLANGE_OUTER_WIDTH - 2 * offset
inner_top = top_width - 2 * offset
cavity_height = WALL_HEIGHT - 2 * FLANGE_THICKNESS
cavity_angle = math.degrees(math.atan((inner_bottom - inner_top) / (2 * cavity_height)))
outer = s3d.extrude("shell", s3d.rect(FLANGE_OUTER_WIDTH, FLANGE_OUTER_LENGTH), WALL_HEIGHT, taper=DRAFT_ANGLE)
inner = s3d.extrude("cavity", s3d.rect(inner_bottom, inner_bottom), cavity_height, taper=cavity_angle)
inner = s3d.at(inner, z=FLANGE_THICKNESS)
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
slot = s3d.box("side_slot", FLANGE_THICKNESS * 2, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=FLANGE_OUTER_WIDTH / 2 - FLANGE_THICKNESS / 2, z=WALL_HEIGHT / 2, ry=90)
s3d.cut(outer, slot)
s3d.hole(outer, HOLE_DIAMETER, depth=WALL_HEIGHT + 2 * FLANGE_THICKNESS, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
recess = s3d.box("rib_recess", RIB_WIDTH, RIB_WIDTH, FLANGE_THICKNESS * 2)
recess = s3d.at(recess, z=-FLANGE_THICKNESS / 2)
frames = s3d.grid(3, 3, RIB_SPACING, RIB_SPACING).move(x=-FLANGE_OUTER_WIDTH / 2 + FLANGE_THICKNESS + RIB_SPACING / 2, y=-FLANGE_OUTER_LENGTH / 2 + FLANGE_THICKNESS + RIB_SPACING / 2)
s3d.cut(outer, s3d.at(recess, on=frames))