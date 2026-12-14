import sand3d as s3d

HEX_RADIUS = 40.0
THICKNESS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_OFFSET_X = -20.0
HOLE_OFFSET_Y = -10.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0
BOSS_FILLET = 1.0

plate = s3d.extrude("plate", s3d.polygon(6, HEX_RADIUS), THICKNESS, on=s3d.Frame().turn(rz=30))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.fillet(boss, BOSS_FILLET, edges="top")
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=HOLE_OFFSET_X, y=HOLE_OFFSET_Y, z=THICKNESS + BOSS_HEIGHT))