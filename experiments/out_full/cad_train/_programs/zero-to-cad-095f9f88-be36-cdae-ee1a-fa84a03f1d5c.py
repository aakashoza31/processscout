import sand3d as s3d
ARM_LENGTH = 45.0
BAR_WIDTH = 12.0
THICKNESS = 8.0
FLANGE_SIZE = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = THICKNESS / 2.0
CLEARANCE = THICKNESS / 2.0
HOLE_OFFSET = ARM_LENGTH - BAR_WIDTH / 2.0
CUTTER_DEPTH = THICKNESS + 2.0 * CLEARANCE
RIB_CENTER_OFFSET = ARM_LENGTH / 2.0 - BAR_WIDTH / 2.0
base = s3d.extrude("vertical_bar", s3d.rect(BAR_WIDTH, ARM_LENGTH * 2.0), THICKNESS)
horizontal = s3d.extrude("horizontal_bar", s3d.rect(ARM_LENGTH * 2.0, BAR_WIDTH), THICKNESS)
flange = s3d.extrude("central_flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE), THICKNESS)
s3d.join(base, horizontal, flange)
pocket_tool = s3d.at(s3d.extrude("underside_pocket_tool", s3d.rect(FLANGE_SIZE - 4.0, FLANGE_SIZE - 4.0), THICKNESS / 2.0 + CLEARANCE), z=-(THICKNESS / 4.0) - CLEARANCE / 2.0)
s3d.cut(base, pocket_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET))
rib = s3d.extrude("rib", s3d.rect(BAR_WIDTH - 2.0, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(4, RIB_CENTER_OFFSET), z=0)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=20.0)