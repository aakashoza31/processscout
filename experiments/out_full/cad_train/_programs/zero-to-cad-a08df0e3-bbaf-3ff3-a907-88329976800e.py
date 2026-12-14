import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
CENTRAL_HOLE_DIA = 12.0
SOCKET_HOLE_DIA = 5.0
SOCKET_HOLE_DEPTH = 4.0
FILLET_RADIUS = 0.7
CHAMFER_DIST = 0.5

cross = s3d.poly([
    (-ARM_WIDTH / 2, -ARM_LENGTH),
    (-ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (-ARM_LENGTH, -ARM_WIDTH / 2),
    (-ARM_LENGTH, ARM_WIDTH / 2),
    (-ARM_WIDTH / 2, ARM_WIDTH / 2),
    (-ARM_WIDTH / 2, ARM_LENGTH),
    (ARM_WIDTH / 2, ARM_LENGTH),
    (ARM_WIDTH / 2, ARM_WIDTH / 2),
    (ARM_LENGTH, ARM_WIDTH / 2),
    (ARM_LENGTH, -ARM_WIDTH / 2),
    (ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (ARM_WIDTH / 2, -ARM_LENGTH),
])
part = s3d.extrude("CrossArm", cross, THICKNESS)
s3d.hole(part, CENTRAL_HOLE_DIA)
s3d.hole(part, SOCKET_HOLE_DIA, depth=SOCKET_HOLE_DEPTH, on=s3d.ring(4, ARM_LENGTH / 2, start=0, angle=360).turn(rz=90))
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER_DIST, edges="top")