import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
FRAME_WALL_THICKNESS = 5.0
FRAME_HEIGHT = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
EDGE_FILLET = 2.0
BOTTOM_FILLET = 1.0
FRAME_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
s3d.fillet(base, BOTTOM_FILLET, edges="bottom")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(BASE_LENGTH, BASE_WIDTH), FRAME_HEIGHT, taper=0), z=BASE_THICKNESS + BOSS_HEIGHT)
opening = s3d.at(s3d.extrude("opening", s3d.rect(BASE_LENGTH - 2 * FRAME_WALL_THICKNESS, BASE_WIDTH - 2 * FRAME_WALL_THICKNESS), FRAME_HEIGHT), z=BASE_THICKNESS + BOSS_HEIGHT)
s3d.cut(frame, opening)
s3d.chamfer(frame, FRAME_CHAMFER, edges="top")
s3d.join(base, boss, frame)
s3d.hole(base, HOLE_DIAMETER, on=[(20,15),(20,-15),(-20,15),(-20,-15),(30,0),(-30,0),(0,25),(0,-25)])