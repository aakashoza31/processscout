import sand3d as s3d

ROD_LENGTH = 80.0
ROD_DIA = 8.0
ROD_CLEARANCE = ROD_DIA + 1.0
COLLAR_EXTRA = 1.0
COLLAR_DIA = ROD_CLEARANCE + COLLAR_EXTRA
BRACKET_ARM_LENGTH = 40.0
BRACKET_ARM_WIDTH = 20.0
BRACKET_THICKNESS = 6.0
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_OFFSET = 12.0
BOLT_SPACING = BRACKET_ARM_WIDTH / 2.0
CHAMFER_SIZE = 1.0

arms = s3d.at(s3d.extrude("arm", s3d.rect(BRACKET_ARM_LENGTH, BRACKET_ARM_WIDTH), BRACKET_THICKNESS), on=s3d.ring(4, BRACKET_ARM_LENGTH / 2))
brackets = s3d.merge(arms)
s3d.hole(brackets, ROD_CLEARANCE)
s3d.hole(brackets, BOLT_HOLE_DIA, on=s3d.ring(4, BRACKET_ARM_LENGTH - BOLT_HOLE_OFFSET).move(y=BOLT_SPACING / 2))
s3d.hole(brackets, BOLT_HOLE_DIA, on=s3d.ring(4, BRACKET_ARM_LENGTH - BOLT_HOLE_OFFSET).move(y=-BOLT_SPACING / 2))
collar = s3d.cylinder("collar", COLLAR_DIA, BRACKET_THICKNESS)
rod = s3d.cylinder("rod", ROD_DIA, ROD_LENGTH)
result = s3d.join(brackets, collar, rod)
s3d.chamfer(result, CHAMFER_SIZE, edges="side", angle=30)
