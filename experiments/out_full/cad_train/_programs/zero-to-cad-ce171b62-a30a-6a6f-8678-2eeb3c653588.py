import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.5
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_DEPTH = 2.5
HOLE_OFFSET = 10.0
HOLE_PITCH = 12.0
CHAMFER = 1.0
HOLES_PER_LEG = 6

plate = s3d.extrude("L bracket", s3d.poly([(-32.5, -32.5), (37.5, -32.5), (37.5, -27.5), (-12.5, -27.5), (-12.5, 37.5), (-32.5, 37.5)], chamfer=CHAMFER), LEG_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-22.5, y=-22.5)
plate = s3d.join(plate, boss)
holes = [(x - 32.5, -22.5) for x in (10, 22, 34, 46, 58, 70)] + [(-22.5, y - 32.5) for y in (22, 34, 46, 58, 70)]
s3d.hole(plate, HOLE_DIAMETER, on=holes, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
