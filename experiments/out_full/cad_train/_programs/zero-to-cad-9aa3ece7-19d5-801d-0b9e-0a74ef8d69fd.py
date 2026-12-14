import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
THICKNESS = 20.0
HOLE_DIAMETER = 10.0
NUM_HOLES_PER_ARM = 4
HOLE_MARGIN = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 2.0
SHOULDER_DIAMETER = 40.0
SHOULDER_HEIGHT = 10.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 8.0

arm_extension = (ARM_LENGTH - ARM_WIDTH) / 2
hole_spacing = (arm_extension - HOLE_MARGIN) / (NUM_HOLES_PER_ARM - 1)
profile = s3d.poly([(-ARM_WIDTH / 2, -ARM_LENGTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2), (-ARM_LENGTH / 2, -ARM_WIDTH / 2), (-ARM_LENGTH / 2, ARM_WIDTH / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-ARM_WIDTH / 2, ARM_LENGTH / 2), (ARM_WIDTH / 2, ARM_LENGTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_LENGTH / 2, ARM_WIDTH / 2), (ARM_LENGTH / 2, -ARM_WIDTH / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (ARM_WIDTH / 2, -ARM_LENGTH / 2)])
base = s3d.extrude("cross", profile, THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.fillet(base, FILLET_RADIUS, edges="chamfer")
r0 = ARM_WIDTH / 2 + HOLE_MARGIN
frames = s3d.ring(4, r0) + s3d.ring(4, r0 + hole_spacing) + s3d.ring(4, r0 + 2 * hole_spacing) + s3d.ring(4, r0 + 3 * hole_spacing)
s3d.hole(base, HOLE_DIAMETER, on=frames)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, SHOULDER_HEIGHT), z=THICKNESS)
s3d.join(base, shoulder)
s3d.hole(base, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=base.face("top"))