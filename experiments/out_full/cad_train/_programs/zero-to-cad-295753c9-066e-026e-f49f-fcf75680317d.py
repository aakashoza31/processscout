import sand3d as s3d

BRACKET_WIDTH = 80
BRACKET_HEIGHT = 5
BRACKET_THICKNESS = 10
FLANGE_WIDTH = 20
FLANGE_LENGTH = 30
HOLE_DIAMETER = 6
BOSS_RADIUS = 10
BOSS_HEIGHT = 20
THROUGH_HOLE_DIAMETER = 8
CHAMFER_DISTANCE = 0.5

plate = s3d.box("plate", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT)
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, BRACKET_THICKNESS, FLANGE_LENGTH), x=-30, z=5)
right_flange = s3d.at(s3d.copy(flange), x=30)
s3d.join(plate, flange, right_flange)
s3d.chamfer(plate, CHAMFER_DISTANCE)

boss = s3d.at(s3d.cone("boss", BOSS_RADIUS * 2, BOSS_HEIGHT, d2=BOSS_RADIUS), z=2.5)
s3d.hole(boss, THROUGH_HOLE_DIAMETER)
s3d.join(plate, boss)
hole_frames = s3d.grid(2, 1, 60, on=s3d.Frame(origin=(0, 0, 20), normal=(0, 1, 0)))
s3d.hole(plate, HOLE_DIAMETER, depth=BRACKET_THICKNESS + 2, on=hole_frames)
