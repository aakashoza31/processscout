import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_THICKNESS = 5.0
BASE_LENGTH = 60.0
LEG_LENGTH = 70.0
LEG_ANGLE = 65.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 6.0
HOLE_CLEARANCE = 2.0
CHAMFER_DISTANCE = 2.0
HOLE_SPACING = 30.0

base_arm = s3d.box("BaseArm", BRACKET_WIDTH, BRACKET_THICKNESS, BASE_LENGTH)
s3d.at(base_arm, x=-19.84, y=-1.5, z=30)
angled_arm = s3d.extrude("AngledArm", s3d.rect(BRACKET_WIDTH, BRACKET_THICKNESS), LEG_LENGTH, both=True)
s3d.chamfer(angled_arm, CHAMFER_DISTANCE, angle=30)
s3d.transform(angled_arm, x=31.72-19.84, y=-1.5, z=35*0.423-30+63, ry=LEG_ANGLE)
s3d.join(base_arm, angled_arm)
rib = s3d.box("CentralRib", RIB_WIDTH, RIB_HEIGHT, BASE_LENGTH)
s3d.at(rib, x=-19.84, y=2.5, z=30)
s3d.join(base_arm, rib)
s3d.hole(base_arm, HOLE_DIAMETER + HOLE_CLEARANCE, on=s3d.grid(2, 1, HOLE_SPACING).move(x=-19.84, y=-1.5).offset(60))