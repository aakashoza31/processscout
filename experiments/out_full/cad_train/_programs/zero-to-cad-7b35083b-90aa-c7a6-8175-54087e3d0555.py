import sand3d as s3d

ARM_LENGTH = 70.0
ARM_THICKNESS = 8.0
ARM_WIDTH = 12.0
BASE_DIAMETER = 40.0
BASE_THICKNESS = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
MOUNTING_HOLE_SPACING = 30.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 8.0

base_radius = BASE_DIAMETER / 2
base = s3d.cylinder("base", BASE_DIAMETER, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)
profile = s3d.poly([
    (base_radius, 0),
    (base_radius, ARM_THICKNESS),
    s3d.arc(center=(base_radius + ARM_WIDTH / 2, ARM_THICKNESS), r=ARM_WIDTH / 2, start=180, end=90),
    (base_radius + ARM_LENGTH, 0),
])
arm = s3d.revolve("arm", profile)
arm = s3d.at(arm, rx=-90)
s3d.soften(arm, FILLET_RADIUS, angle=30)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_OFFSET)
rib = s3d.at(rib, x=base_radius + ARM_WIDTH / 2, y=ARM_THICKNESS / 2, z=BASE_THICKNESS)
s3d.join(base, arm, rib)
