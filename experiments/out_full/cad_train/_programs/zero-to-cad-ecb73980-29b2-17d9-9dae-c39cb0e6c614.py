import sand3d as s3d
ARM_LENGTH = 10
ARM_WIDTH = 20
ARM_THICKNESS = 5
TAB_WIDTH = 5
TAB_HEIGHT = 3

profile = s3d.poly([
    (-ARM_WIDTH / 2, -ARM_THICKNESS / 2),
    (ARM_WIDTH / 2, -ARM_THICKNESS / 2),
    (ARM_WIDTH / 2, ARM_THICKNESS / 2),
    (TAB_WIDTH / 2, ARM_THICKNESS / 2),
    (TAB_WIDTH / 2, ARM_THICKNESS / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, ARM_THICKNESS / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, ARM_THICKNESS / 2),
    (-ARM_WIDTH / 2, ARM_THICKNESS / 2),
])
s3d.extrude("ExtrudedProfile", profile, ARM_LENGTH)