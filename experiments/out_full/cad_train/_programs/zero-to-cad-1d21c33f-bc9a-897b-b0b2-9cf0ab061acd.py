import sand3d as s3d

BASE_RADIUS = 30.0
OVERALL_HEIGHT = 50.0
TOP_RADIUS = 15.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
FILLET_RADIUS = 1.0
TAPER_HEIGHT = 10.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 3.0
NUM_GROOVES = 8

body = s3d.revolve("Knob", [(0, 0), (BASE_RADIUS, 0), (BASE_RADIUS, OVERALL_HEIGHT - TAPER_HEIGHT), (TOP_RADIUS, OVERALL_HEIGHT), (BOSS_RADIUS, OVERALL_HEIGHT), (BOSS_RADIUS, OVERALL_HEIGHT + BOSS_HEIGHT), (0, OVERALL_HEIGHT + BOSS_HEIGHT)])
s3d.fillet(body, FILLET_RADIUS)

def groove(angle):
    tool = s3d.box("Groove cutter", GROOVE_DEPTH, 2 * BASE_RADIUS, GROOVE_WIDTH)
    tool = s3d.transform(tool, rz=angle)
    return s3d.at(tool, x=BASE_RADIUS - GROOVE_DEPTH / 2, y=-BASE_RADIUS, z=OVERALL_HEIGHT * 0.6 - GROOVE_WIDTH / 2)

for angle in [0, 45, 90, 135, 180, 225, 270, 315]:
    s3d.cut(body, groove(angle))