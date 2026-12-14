import sand3d as s3d

OVERALL_ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
TAB_LENGTH = 10.0
TAB_WIDTH = 20.0
THICKNESS = 8.0
CLEARANCE_HOLE_DIAMETER = 6.0
MILLED_HOLE_DIAMETER = 5.0
HOLE_OFFSET = 18.0
BOTTOM_RIB_THICKNESS = 1.5
BOTTOM_RIB_WIDTH = 6.0
BOTTOM_RIB_LENGTH = OVERALL_ARM_LENGTH + TAB_LENGTH - 5.0
ARM_LENGTH = OVERALL_ARM_LENGTH + TAB_LENGTH
TAB_CENTER_OFFSET = ARM_WIDTH / 2 + OVERALL_ARM_LENGTH + TAB_LENGTH + TAB_LENGTH / 2
TAB_HOLE_OFFSET = ARM_WIDTH / 2 + OVERALL_ARM_LENGTH + TAB_LENGTH
RIB_CENTER_OFFSET = ARM_WIDTH / 2 + BOTTOM_RIB_LENGTH / 2

plate = s3d.box("cross plate", ARM_WIDTH, ARM_WIDTH, THICKNESS)
arm = s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, THICKNESS), x=ARM_LENGTH / 2 + ARM_WIDTH / 2)
plate = s3d.join(plate, arm, s3d.transform(s3d.copy(arm), mirror="x"))
vertical_arm = s3d.at(s3d.box("vertical arm", ARM_WIDTH, ARM_LENGTH, THICKNESS), y=ARM_LENGTH / 2 + ARM_WIDTH / 2)
plate = s3d.join(plate, vertical_arm, s3d.transform(s3d.copy(vertical_arm), mirror="y"))
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, THICKNESS), x=TAB_CENTER_OFFSET)
plate = s3d.join(plate, tab, s3d.transform(s3d.copy(tab), mirror="x"))
tab_y = s3d.at(s3d.box("vertical tab", TAB_WIDTH, TAB_LENGTH, THICKNESS), y=TAB_CENTER_OFFSET)
plate = s3d.join(plate, tab_y, s3d.transform(s3d.copy(tab_y), mirror="y"))
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, TAB_HOLE_OFFSET))
s3d.hole(plate, MILLED_HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET))
rib = s3d.at(s3d.box("rib", BOTTOM_RIB_LENGTH, BOTTOM_RIB_WIDTH, BOTTOM_RIB_THICKNESS), x=RIB_CENTER_OFFSET, z=-BOTTOM_RIB_THICKNESS)
ribs = [rib, s3d.transform(s3d.copy(rib), mirror="x")]
rib_y = s3d.at(s3d.box("vertical rib", BOTTOM_RIB_WIDTH, BOTTOM_RIB_LENGTH, BOTTOM_RIB_THICKNESS), y=RIB_CENTER_OFFSET, z=-BOTTOM_RIB_THICKNESS)
ribs.extend([rib_y, s3d.transform(s3d.copy(rib_y), mirror="y")])
s3d.join(plate, ribs)
