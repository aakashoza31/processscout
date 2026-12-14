import sand3d as s3d
TOTAL_SPAN = 80.0
ARM_WIDTH = 15.0
THICKNESS = 10.0
CENTRAL_HEX_FLAT = 20.0
CENTRAL_HEX_DEPTH = 5.0
HOLE_DIA = 5.0
CHAMFER = 1.0
ARM_HALF_LENGTH = (TOTAL_SPAN - ARM_WIDTH) / 2.0
RIB_WIDTH = 3.0
RIB_HEIGHT = THICKNESS - 1.0
RIB_LENGTH = ARM_HALF_LENGTH - ARM_WIDTH / 2.0

cross = s3d.extrude("CrossBrace", s3d.poly([(-ARM_WIDTH/2, -TOTAL_SPAN/2), (ARM_WIDTH/2, -TOTAL_SPAN/2), (ARM_WIDTH/2, -ARM_WIDTH/2), (TOTAL_SPAN/2, -ARM_WIDTH/2), (TOTAL_SPAN/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, TOTAL_SPAN/2), (-ARM_WIDTH/2, TOTAL_SPAN/2), (-ARM_WIDTH/2, ARM_WIDTH/2), (-TOTAL_SPAN/2, ARM_WIDTH/2), (-TOTAL_SPAN/2, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_WIDTH/2)]), THICKNESS)
s3d.chamfer(cross, CHAMFER, edges="top", angle=45)
s3d.pocket(cross, s3d.polygon(6, CENTRAL_HEX_FLAT), depth=CENTRAL_HEX_DEPTH, on=cross.face("bottom"))
hole_frames = s3d.ring(4, ARM_HALF_LENGTH * 0.6) + s3d.ring(4, ARM_HALF_LENGTH * 0.2)
s3d.hole(cross, HOLE_DIA, depth=THICKNESS, on=hole_frames)
rib = s3d.extrude("StrengtheningRib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
rib_pair = s3d.copy(rib)
ribs_a = s3d.at(rib, x=RIB_WIDTH, y=ARM_WIDTH/2 + RIB_LENGTH/2, z=0, on=s3d.ring(4, 0))
ribs_b = s3d.at(rib_pair, x=-RIB_WIDTH, y=ARM_WIDTH/2 + RIB_LENGTH/2, z=0, on=s3d.ring(4, 0))
s3d.join(cross, ribs_a, ribs_b)