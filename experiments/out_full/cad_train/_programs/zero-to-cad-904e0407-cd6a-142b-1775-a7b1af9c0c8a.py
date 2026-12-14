import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_THICKNESS = 5.0
CLIP_LENGTH = 30.0
CLIP_WIDTH = 20.0
CLIP_HEIGHT = 15.0
CLIP_THICKNESS = 5.0
REINFORCEMENT_LENGTH = 25.0
REINFORCEMENT_WIDTH = 12.0
REINFORCEMENT_THICKNESS = 4.0
SLOT_LENGTH = 18.0
SLOT_WIDTH = 6.0
CHAMFER_DISTANCE = 1.0
EMBED = 1.0
OVERLAP = 2.0

clip_x = BASE_WIDTH / 2 + CLIP_LENGTH / 2 - EMBED
reinforcement_x = BASE_WIDTH / 2 + CLIP_LENGTH + REINFORCEMENT_LENGTH / 2 - OVERLAP
x_offset = (clip_x + CLIP_LENGTH / 2 + reinforcement_x + REINFORCEMENT_LENGTH / 2 - BASE_WIDTH / 2) / 2
base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS), x=-x_offset)
clip = s3d.at(s3d.box("clip", CLIP_LENGTH, CLIP_WIDTH, CLIP_HEIGHT), x=clip_x - x_offset, z=BASE_THICKNESS + (CLIP_HEIGHT - EMBED) / 2 - CLIP_HEIGHT / 2)
reinforcement = s3d.at(s3d.box("reinforcement", REINFORCEMENT_LENGTH, REINFORCEMENT_WIDTH, REINFORCEMENT_THICKNESS), x=reinforcement_x - x_offset, z=BASE_THICKNESS + CLIP_HEIGHT / 2 - REINFORCEMENT_THICKNESS / 2)
s3d.chamfer(reinforcement, CHAMFER_DISTANCE, edges="side")
slot = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), REINFORCEMENT_THICKNESS + 0.01), x=reinforcement_x - x_offset, z=BASE_THICKNESS + CLIP_HEIGHT / 2 - REINFORCEMENT_THICKNESS / 2 - 0.005)
s3d.cut(reinforcement, slot)
s3d.join(base, clip, reinforcement)