import sand3d as s3d

ARM_LENGTH = 60.0
ARM_WIDTH = 30.0
MATERIAL_THICKNESS = 5.0
OUTER_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2

horizontal = s3d.box("HorizontalLeg", ARM_LENGTH, MATERIAL_THICKNESS, MATERIAL_THICKNESS)
vertical = s3d.box("VerticalLeg", MATERIAL_THICKNESS, ARM_WIDTH, MATERIAL_THICKNESS)
leg = s3d.join(horizontal, vertical)
s3d.hole(leg, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(x=25.0, y=2.5))