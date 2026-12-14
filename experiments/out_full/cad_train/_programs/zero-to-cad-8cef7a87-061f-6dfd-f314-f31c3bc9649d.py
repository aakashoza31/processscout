import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 70.0
THICKNESS = 5.0
LIP_HEIGHT = 2.0
LIP_THICKNESS = 3.0
CHAMFER_SIZE = 0.5
PETAL_LENGTH = 25.0
PETAL_WIDTH = 12.0
PETAL_COUNT = 12
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 30.0
RIB_WIDTH = 4.0
RIB_SPACING_DEG = 20.0
RIB_LENGTH = OUTER_DIAMETER - INNER_DIAMETER

base = s3d.cylinder("Vent", OUTER_DIAMETER, THICKNESS)
lip = s3d.tube("lip", OUTER_DIAMETER + LIP_THICKNESS, OUTER_DIAMETER, LIP_HEIGHT)
lip = s3d.at(lip, z=0)
s3d.join(base, lip)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(18, OUTER_DIAMETER / 2, angle=340), z=0)
s3d.join(base, ribs)
petal_profile = s3d.poly([(0, 0), (PETAL_WIDTH / 2, PETAL_LENGTH - PETAL_WIDTH / 2), s3d.spline([(PETAL_WIDTH / 2, PETAL_LENGTH - PETAL_WIDTH / 2), (PETAL_WIDTH / 2, PETAL_LENGTH), (0, PETAL_LENGTH + PETAL_WIDTH / 2)]), (-PETAL_WIDTH / 2, PETAL_LENGTH - PETAL_WIDTH / 2)])
petals = s3d.extrude("petal cutters", petal_profile, THICKNESS + LIP_HEIGHT + CHAMFER_SIZE * 4)
petals = s3d.at(petals, on=s3d.ring(PETAL_COUNT, 0), z=-CHAMFER_SIZE * 2)
s3d.cut(base, petals)