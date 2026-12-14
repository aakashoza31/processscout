import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 12.0
RIB_OFFSET = 10.0
BLIND_HOLE_DIA = 4.0
BLIND_HOLE_DEPTH = 6.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.5

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
ribs = s3d.extrude("Rib cutter", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH + CHAMFER_DIST)
ribs = s3d.at(ribs, z=ARM_THICKNESS - RIB_DEPTH / 2 - (RIB_DEPTH + CHAMFER_DIST) / 2)
ribs = s3d.at(ribs, on=s3d.grid(6, 1, RIB_SPACING).move(x=-30.0))
s3d.cut(arm, ribs)
s3d.hole(arm, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, -ARM_WIDTH / 2, ARM_THICKNESS / 2), normal=(0, -1, 0)))
s3d.chamfer(arm, CHAMFER_DIST, angle=20)