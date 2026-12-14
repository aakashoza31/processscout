import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
MATERIAL_THICKNESS = 5.0
CABLE_SLOT_WIDTH = 10.0
CABLE_SLOT_HEIGHT = 20.0
POCKET_DIAMETER = 25.0
POCKET_DEPTH = 3.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_SPACING = 30.0
RIB_THICKNESS = 1.0
RIB_WIDTH = 5.0
RIB_LENGTH = BRACKET_LENGTH - 20.0
CHAMFER_ANGLE = 20.0
CHAMFER_DISTANCE = MATERIAL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))

bracket = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_DISTANCE), MATERIAL_THICKNESS)
s3d.hole(bracket, CABLE_SLOT_WIDTH, on=[(0, -((CABLE_SLOT_HEIGHT - CABLE_SLOT_WIDTH) / 2)), (0, (CABLE_SLOT_HEIGHT - CABLE_SLOT_WIDTH) / 2)])
# Join the overlapping semicircular ends and rectangular middle as one round-ended slot.
s3d.hole(bracket, CABLE_SLOT_WIDTH, on=(0, 0))
s3d.pocket(bracket, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=bracket.face("top"))
s3d.hole(bracket, CLEARANCE_HOLE_DIAMETER, on=[(-CLEARANCE_HOLE_SPACING / 2, 0), (CLEARANCE_HOLE_SPACING / 2, 0), (0, CLEARANCE_HOLE_SPACING / 2)])
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS)
rib = s3d.at(rib, z=-RIB_THICKNESS)
s3d.join(bracket, rib)