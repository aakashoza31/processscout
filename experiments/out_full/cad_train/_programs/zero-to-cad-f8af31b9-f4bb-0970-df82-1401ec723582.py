import sand3d as s3d

OUTER_DIA = 50
BASE_THK = 10
BODY_LEN = 70
THREAD_LEN = 40
THREAD_PITCH = 2
THREAD_DIA = 30
THREAD_ROOT_DIA = THREAD_DIA - 2 * THREAD_PITCH
FILLET_RAD = 2
BASE_HOLE_DIA = 5
NUM_BASE_HOLES = 4
HOLE_OFFSET_RADIUS = OUTER_DIA / 2 - 8
SLOT_WIDTH = 6
SLOT_LEN = 30
BOSS_DIA = 15
BOSS_HEIGHT = 8
POCKET_WIDTH = 12
POCKET_HEIGHT = 10
POCKET_DEPTH = 6

body = s3d.at(s3d.cylinder("Body", OUTER_DIA, BODY_LEN), z=BASE_THK)
s3d.cut(body, s3d.at(s3d.cylinder("Thread cavity", THREAD_ROOT_DIA, THREAD_LEN), z=BASE_THK))
hole_frames = s3d.ring(NUM_BASE_HOLES, HOLE_OFFSET_RADIUS, on=body.face("top"))
s3d.hole(body, BASE_HOLE_DIA, depth=BASE_THK + BODY_LEN, on=hole_frames)
slot = s3d.at(s3d.box("Side slot", OUTER_DIA, SLOT_WIDTH, SLOT_LEN), x=OUTER_DIA / 2, y=0, z=BASE_THK + BODY_LEN / 2)
s3d.cut(body, slot)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=BASE_THK + BODY_LEN - BOSS_HEIGHT)
s3d.join(body, boss)
pocket = s3d.at(s3d.box("Pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=OUTER_DIA / 2 - POCKET_DEPTH / 2, z=BASE_THK + BODY_LEN / 2)
s3d.cut(body, pocket)
s3d.chamfer(body, FILLET_RAD, angle=30)