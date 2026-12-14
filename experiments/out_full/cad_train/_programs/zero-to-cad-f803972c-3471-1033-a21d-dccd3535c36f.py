import sand3d as s3d

TEE_DIA = 30
BRANCH_DIA = 20
WALL_THICK = 5
TEE_LEN = 50
BRANCH_LEN = 40
INSERT_DIA = 12
INSERT_LEN = 25
THREAD_PITCH = 3
THREAD_TURNS = int(INSERT_LEN / THREAD_PITCH)
THREAD_RADIUS = INSERT_DIA / 2 - 0.6
THREAD_DEPTH = 0.8
CHAMFER_SIZE = 0.5
CUTTER_EXTRA = 2

tee = s3d.tube("tee", TEE_DIA, TEE_DIA - 2 * WALL_THICK, TEE_LEN)
s3d.chamfer(tee, CHAMFER_SIZE, edges="top bottom")
bore = s3d.at(s3d.cylinder("insert bore", INSERT_DIA, INSERT_LEN), x=BRANCH_LEN / 2 - INSERT_LEN / 2, z=TEE_LEN / 2, ry=90)
s3d.cut(tee, bore)