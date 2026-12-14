import sand3d as s3d

CENTRAL_PLATE_DIA = 40.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
PLATE_THICKNESS = 8.0
FASTENER_HOLE_DIA = 5.0
HOLE_SPACING = 12.0
CHAMFER_SIZE = 1.0

plate = s3d.cylinder("cross_plate", CENTRAL_PLATE_DIA, PLATE_THICKNESS)
arm_offset = CENTRAL_PLATE_DIA / 2 + ARM_LENGTH / 2 - ARM_WIDTH / 2
arms = [
    s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, PLATE_THICKNESS), y=arm_offset),
    s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, PLATE_THICKNESS), y=-arm_offset),
    s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, PLATE_THICKNESS), x=arm_offset),
    s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, PLATE_THICKNESS), x=-arm_offset),
]
s3d.join(plate, arms)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
hole_start = CENTRAL_PLATE_DIA / 2 + ARM_WIDTH / 2 + HOLE_SPACING / 2
holes = s3d.ring(2, hole_start + HOLE_SPACING / 2, angle=360)
# Four radial arms each have two holes at different radii; build the two rings.
s3d.hole(plate, FASTENER_HOLE_DIA, on=s3d.ring(4, hole_start))
s3d.hole(plate, FASTENER_HOLE_DIA, on=s3d.ring(4, hole_start + HOLE_SPACING))