import sand3d as s3d

ARM_LENGTH = 80.0
START_WIDTH = 20.0
START_THICKNESS = 10.0
MID_WIDTH = 25.0
MID_THICKNESS = 12.0
END_WIDTH = 15.0
END_THICKNESS = 8.0
MID_OFFSET = ARM_LENGTH * 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0
RIB_HEIGHT = 4.0
RIB_PENETRATION = 2.0

arm = s3d.loft("Lofted arm",
    s3d.at(s3d.rect(START_WIDTH, START_THICKNESS), z=ARM_LENGTH / 2),
    s3d.at(s3d.rect(MID_WIDTH, MID_THICKNESS), z=ARM_LENGTH / 2 + MID_OFFSET),
    s3d.at(s3d.rect(END_WIDTH, END_THICKNESS), z=ARM_LENGTH * 1.5))
s3d.chamfer(arm, CHAMFER_SIZE)
s3d.hole(arm, HOLE_DIAMETER, on=s3d.Frame((HOLE_OFFSET, 0, ARM_LENGTH * 1.5)))
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), ARM_LENGTH)
rib_y = START_THICKNESS / 2 - RIB_PENETRATION - RIB_HEIGHT / 2
rib_a = s3d.at(rib, x=-RIB_SPACING / 2, y=rib_y)
rib_b = s3d.at(s3d.copy(rib), x=RIB_SPACING / 2, y=rib_y)
s3d.join(arm, rib_a, rib_b)