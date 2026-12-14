import sand3d as s3d
import math

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_HEIGHT = 12
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4
COUNTERBORE_DIAMETER = 6
COUNTERBORE_DEPTH = 5
SLOT_WIDTH = 6
SLOT_DEPTH = 6
RIB_WIDTH = 8
RIB_EXTRUDE = 2
POCKET_WIDTH = 10
POCKET_DEPTH = 10

body = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.Frame((0, 0, ARM_HEIGHT / 2), (1, 0, 0)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.Frame((-ARM_LENGTH / 2, 0, ARM_HEIGHT / 2), (-1, 0, 0)))
slot = s3d.extrude("side slot tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), ARM_HEIGHT, both=True)
s3d.cut(body, s3d.at(slot, y=ARM_WIDTH / 2 - SLOT_DEPTH / 2))
rib_profile = s3d.poly([(-RIB_WIDTH / 2, -RIB_WIDTH * math.sqrt(3) / 6), (RIB_WIDTH / 2, -RIB_WIDTH * math.sqrt(3) / 6), (0, RIB_WIDTH * math.sqrt(3) / 3)])
rib = s3d.extrude("top triangular rib", rib_profile, RIB_EXTRUDE)
s3d.join(body, s3d.at(rib, y=-ARM_WIDTH / 4, z=ARM_HEIGHT / 2 - 0.05))
pocket_tool = s3d.extrude("end pocket tool", s3d.rect(POCKET_WIDTH, POCKET_DEPTH), POCKET_DEPTH, both=True)
s3d.cut(body, s3d.at(pocket_tool, x=ARM_LENGTH / 2 - POCKET_DEPTH / 2 + CHAMFER_DISTANCE, ry=90))