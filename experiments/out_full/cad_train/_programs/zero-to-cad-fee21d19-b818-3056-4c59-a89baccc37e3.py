import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 60.0
BLOCK_HGT = 20.0
HOLE_DIA = 5.0
CENTRAL_HOLE_DIA = 10.0
NUM_HOLES = 8
HOLE_CIRCLE_RADIUS = 20.0
CHAMFER_DISTANCE = 1.5
BOSS_HEIGHT = 5.0
BOSS_DIA = 15.0
RIB_THICK = 5.0
RIB_HEIGHT = 10.0
RIB_LEN = 30.0

base = s3d.box("result", BLOCK_LEN, BLOCK_WID, BLOCK_HGT)
s3d.hole(base, CENTRAL_HOLE_DIA)
s3d.hole(base, HOLE_DIA, on=s3d.ring(NUM_HOLES, HOLE_CIRCLE_RADIUS))

def rib(x, y, along_y=False):
    if along_y:
        ob = s3d.box("rib", RIB_THICK, RIB_LEN, RIB_HEIGHT)
    else:
        ob = s3d.box("rib", RIB_LEN, RIB_THICK, RIB_HEIGHT)
    return s3d.at(ob, x=x, y=y)

ribs = [
    rib(0, BLOCK_WID / 2 - RIB_THICK / 2),
    rib(0, -BLOCK_WID / 2 + RIB_THICK / 2),
    rib(BLOCK_LEN / 2 - RIB_THICK / 2, 0, True),
    rib(-BLOCK_LEN / 2 + RIB_THICK / 2, 0, True),
]
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=BLOCK_HGT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_DISTANCE)