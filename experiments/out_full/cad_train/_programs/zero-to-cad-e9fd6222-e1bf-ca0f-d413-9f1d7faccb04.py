import sand3d as s3d

ARM_LENGTH = 80.0
ARM_THICKNESS = 20.0
ROOT_WIDTH = 30.0
TIP_WIDTH = 15.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
THREAD_DIAMETER = 6.0

base = s3d.loft("Base", s3d.at(s3d.rect(ROOT_WIDTH, ARM_THICKNESS), z=0), s3d.at(s3d.rect(TIP_WIDTH, ARM_THICKNESS), z=ARM_LENGTH))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), ARM_LENGTH)
ribs = s3d.at(rib, on=[s3d.Frame((-(ROOT_WIDTH - RIB_WIDTH) / 2, 0, 0)), s3d.Frame((0, 0, 0)), s3d.Frame(((ROOT_WIDTH - RIB_WIDTH) / 2, 0, 0))])
s3d.join(base, ribs)
s3d.hole(base, THREAD_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")