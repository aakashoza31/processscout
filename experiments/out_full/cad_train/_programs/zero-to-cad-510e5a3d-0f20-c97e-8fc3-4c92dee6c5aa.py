import sand3d as s3d

BASE_WIDTH = 60.0
BASE_THICKNESS = 30.0
BASE_HEIGHT = 8.0
BASE_CORNER_RADIUS = 2.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 3.0
ARM_THICKNESS = 3.0
ARM_WIDTH = 10.0
ARM_LENGTH = 15.0
ARM_OFFSET_FROM_TOP = 3.0
TAB_LENGTH = 6.0
TAB_WIDTH = 4.0
TAB_HEIGHT = 5.0
HINGE_GAP = 0.6
CHAMFER_SIZE = 0.5
BOOLEAN_OVERLAP = CHAMFER_SIZE / 100.0

base = s3d.extrude("Parametric part", s3d.rect(BASE_WIDTH, BASE_THICKNESS, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT)
rib = s3d.at(rib, y=BASE_THICKNESS / 2 + RIB_DEPTH / 2 - BOOLEAN_OVERLAP, z=BASE_HEIGHT - RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_SIZE)
s3d.join(base, rib)
arm_center_z = BASE_HEIGHT - ARM_OFFSET_FROM_TOP - ARM_WIDTH / 2
arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH + BOOLEAN_OVERLAP, ARM_THICKNESS), ARM_WIDTH)
arm = s3d.at(arm, x=BASE_WIDTH / 2 + ARM_LENGTH / 2 - BOOLEAN_OVERLAP, z=arm_center_z - ARM_WIDTH / 2)
s3d.join(base, arm)
tab_center_z = BASE_HEIGHT - ARM_OFFSET_FROM_TOP - TAB_WIDTH / 2
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH + BOOLEAN_OVERLAP, TAB_HEIGHT), TAB_WIDTH)
tab = s3d.at(tab, x=BASE_WIDTH / 2 + ARM_LENGTH + TAB_LENGTH / 2 - BOOLEAN_OVERLAP, z=tab_center_z - TAB_WIDTH / 2)
s3d.join(base, tab)
slot_depth_z = ARM_THICKNESS + TAB_LENGTH + 2
slot = s3d.extrude("hinge clearance", s3d.rect(HINGE_GAP, ARM_WIDTH * 0.6), slot_depth_z)
slot = s3d.at(slot, x=BASE_WIDTH / 2 + ARM_LENGTH / 2, z=0)
s3d.cut(base, slot)