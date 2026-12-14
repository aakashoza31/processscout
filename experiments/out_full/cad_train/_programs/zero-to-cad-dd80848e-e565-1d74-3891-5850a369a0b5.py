import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 30
THICKNESS = 10
WALL_THICKNESS = 4
SLOT_WIDTH = 6
SLOT_MARGIN = 5
SLOT_DEPTH = THICKNESS - 2
BOSS_DIAMETER = 20
BOSS_HEIGHT = 8
FILLET_RADIUS = 1.5

cross = s3d.extrude("cross", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
other_bar = s3d.extrude("other bar", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
s3d.join(cross, other_bar)
s3d.fillet(cross, FILLET_RADIUS, edges="side")

pocket_frames = [
    s3d.Frame((ARM_LENGTH / 2 - SLOT_MARGIN, 0, THICKNESS)),
    s3d.Frame((0, ARM_LENGTH / 2 - SLOT_MARGIN, THICKNESS)),
    s3d.Frame((-ARM_LENGTH / 2 + SLOT_MARGIN, 0, THICKNESS)),
    s3d.Frame((0, -ARM_LENGTH / 2 + SLOT_MARGIN, THICKNESS)),
]
s3d.pocket(
    cross,
    s3d.rect(SLOT_WIDTH, ARM_WIDTH - 2 * WALL_THICKNESS),
    depth=SLOT_DEPTH,
    on=pocket_frames,
)

boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(cross, boss)
