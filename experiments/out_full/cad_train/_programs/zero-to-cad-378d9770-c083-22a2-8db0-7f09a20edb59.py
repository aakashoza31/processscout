import sand3d as s3d
BOSS_RADIUS = 10.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
THICKNESS = 8.0
RIB_WIDTH = 8.0
RIB_LENGTH = 20.0
RIB_DEPTH = 3.0
PIN_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("cross plate", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
other_arm = s3d.extrude("cross arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
s3d.join(plate, other_arm)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, THICKNESS)
s3d.join(plate, boss)
positions = [(ARM_LENGTH / 2, 0), (-ARM_LENGTH / 2, 0), (0, ARM_LENGTH / 2), (0, -ARM_LENGTH / 2)]
pocket = s3d.at(s3d.extrude("pocket cutter", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_DEPTH), z=THICKNESS - RIB_DEPTH)
s3d.cut(plate, s3d.at(s3d.copy(pocket), x=positions[0][0], y=positions[0][1]), s3d.at(s3d.copy(pocket), x=positions[1][0], y=positions[1][1]), s3d.at(s3d.copy(pocket), x=positions[2][0], y=positions[2][1]), s3d.at(s3d.copy(pocket), x=positions[3][0], y=positions[3][1]))
s3d.delete(pocket)
s3d.hole(plate, PIN_HOLE_DIAMETER, depth=THICKNESS + 2, on=positions)
s3d.chamfer(plate, CHAMFER_SIZE)