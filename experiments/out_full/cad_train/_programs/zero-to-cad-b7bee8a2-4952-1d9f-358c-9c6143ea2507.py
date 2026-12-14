import sand3d as s3d

ARM_LENGTH = 70.0
ARM_WIDTH = 20.0
THICKNESS = 8.0
HOOK_RADIUS = 10.0
CLEARANCE_HOLE_DIA = 4.0
CLEARANCE_HOLE_POS = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DEPTH = 0.5

lever = s3d.extrude("Lever", s3d.poly([(-ARM_LENGTH / 2, -ARM_WIDTH / 2), (ARM_LENGTH / 2 - HOOK_RADIUS, -ARM_WIDTH / 2), s3d.arc(center=(ARM_LENGTH / 2 - HOOK_RADIUS, 0), r=HOOK_RADIUS, start=-90, end=90), (-ARM_LENGTH / 2, ARM_WIDTH / 2)]), THICKNESS)
s3d.hole(lever, CLEARANCE_HOLE_DIA, on=(CLEARANCE_HOLE_POS - ARM_LENGTH / 2, 0))
s3d.chamfer(lever, CHAMFER_DEPTH, edges="hole")
s3d.fillet(lever, FILLET_RADIUS, edges="top bottom")