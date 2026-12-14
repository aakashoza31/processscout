import sand3d as s3d

PLATE_THICKNESS = 5
BOSS_WIDTH = 30
ARM_LENGTH = 50
ARM_WIDTH = 20
SLOT_WIDTH = 10
SLOT_LENGTH = ARM_LENGTH - BOSS_WIDTH / 2 - 5
SLOT_CENTER_OFFSET = BOSS_WIDTH / 2 + (ARM_LENGTH - SLOT_LENGTH) / 2
HOLE_DIAMETER = 8
HOLE_OFFSET = 10
FILLET_RADIUS = 3
CHAMFER_DISTANCE = 1
RIB_HEIGHT = 2
RIB_WIDTH = ARM_WIDTH - 4
RIB_SPACING = 15
RIB_COUNT_ALONG_ARM = int((ARM_LENGTH - 10) // RIB_SPACING)

base = s3d.at(s3d.extrude("cross_plate", s3d.rect(BOSS_WIDTH, BOSS_WIDTH), PLATE_THICKNESS), z=-PLATE_THICKNESS / 2)
arm_offset = BOSS_WIDTH / 2 + ARM_LENGTH / 2
arms = [
    s3d.at(s3d.extrude("north_arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), PLATE_THICKNESS), y=arm_offset, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("south_arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), PLATE_THICKNESS), y=-arm_offset, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("east_arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), PLATE_THICKNESS), x=arm_offset, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("west_arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), PLATE_THICKNESS), x=-arm_offset, z=-PLATE_THICKNESS / 2),
]
s3d.join(base, arms)
s3d.fillet(base, FILLET_RADIUS, edges="all")
slots = [
    s3d.at(s3d.extrude("north_slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2), y=SLOT_CENTER_OFFSET, z=-PLATE_THICKNESS / 2 - 1),
    s3d.at(s3d.extrude("south_slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2), y=-SLOT_CENTER_OFFSET, z=-PLATE_THICKNESS / 2 - 1),
    s3d.at(s3d.extrude("east_slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2), x=SLOT_CENTER_OFFSET, z=-PLATE_THICKNESS / 2 - 1),
    s3d.at(s3d.extrude("west_slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2), x=-SLOT_CENTER_OFFSET, z=-PLATE_THICKNESS / 2 - 1),
]
s3d.cut(base, slots)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET)])
for i in range(1, RIB_COUNT_ALONG_ARM + 1):
    offset = BOSS_WIDTH / 2 + i * RIB_SPACING
    rib_z = -PLATE_THICKNESS / 2 - RIB_HEIGHT
    ribs = [
        s3d.at(s3d.extrude("north_rib", s3d.rect(RIB_WIDTH, RIB_SPACING), RIB_HEIGHT), y=offset, z=rib_z),
        s3d.at(s3d.extrude("south_rib", s3d.rect(RIB_WIDTH, RIB_SPACING), RIB_HEIGHT), y=-offset, z=rib_z),
        s3d.at(s3d.extrude("east_rib", s3d.rect(RIB_SPACING, RIB_WIDTH), RIB_HEIGHT), x=offset, z=rib_z),
        s3d.at(s3d.extrude("west_rib", s3d.rect(RIB_SPACING, RIB_WIDTH), RIB_HEIGHT), x=-offset, z=rib_z),
    ]
    s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all", angle=80)
s3d.transform(base, z=PLATE_THICKNESS / 2 + RIB_HEIGHT)