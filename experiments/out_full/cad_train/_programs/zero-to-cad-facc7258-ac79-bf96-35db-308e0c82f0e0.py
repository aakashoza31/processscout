import sand3d as s3d

HUB_RADIUS = 12
HUB_HEIGHT = 10
ARM_LENGTH = 40
ARM_WIDTH = 12
ARM_THICKNESS = HUB_HEIGHT
HOLE_COUNT = 3
HOLE_SPACING = 12
HOLE_OFFSET = 6
SCREW_DIA = 5.5
CBORE_DIA = 8
CBORE_DEPTH = 4
RIB_WIDTH = 3
RIB_HEIGHT = 5
RIB_SPACING = 10
ARM_OVERLAP = 2

def make_arm():
    arm_center_x = HUB_RADIUS - ARM_OVERLAP + ARM_LENGTH / 2
    arm = s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), x=arm_center_x)
    ribs = []
    for x in (HUB_RADIUS, HUB_RADIUS + RIB_SPACING, HUB_RADIUS + 2 * RIB_SPACING, HUB_RADIUS + 3 * RIB_SPACING):
        for y in (ARM_WIDTH / 2 + RIB_HEIGHT / 2, -(ARM_WIDTH / 2 + RIB_HEIGHT / 2)):
            ribs.append(s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, ARM_THICKNESS), x=x, y=y))
    s3d.join(arm, ribs)
    s3d.hole(arm, SCREW_DIA, cbore=(CBORE_DIA, CBORE_DEPTH), on=[(HUB_RADIUS + HOLE_OFFSET, 0), (HUB_RADIUS + HOLE_OFFSET + HOLE_SPACING, 0), (HUB_RADIUS + HOLE_OFFSET + 2 * HOLE_SPACING, 0)])
    return arm

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.hole(hub, SCREW_DIA, cbore=(CBORE_DIA, CBORE_DEPTH))
s3d.hole(hub, SCREW_DIA, on=s3d.ring(4, HUB_RADIUS - 4))
arm = make_arm()
arm_90 = s3d.transform(s3d.copy(arm), rz=90)
arm_180 = s3d.transform(s3d.copy(arm), rz=180)
arm_270 = s3d.transform(s3d.copy(arm), rz=270)
s3d.join(hub, arm, arm_90, arm_180, arm_270)