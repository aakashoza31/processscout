import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
HEX_DIAMETER = 30.0
CHAMFER_DISTANCE = 1.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 4.0
BLIND_PATTERN_RADIUS = 20.0
OUTER_CHAMFER = 0.5
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 4.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
hex_tool = s3d.extrude("hex opening tool", s3d.polygon(6, HEX_DIAMETER), PLATE_THICKNESS)
s3d.cut(plate, hex_tool)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=45)
s3d.hole(plate, BLIND_HOLE_DIAMETER, on=s3d.ring(6, BLIND_PATTERN_RADIUS), depth=BLIND_HOLE_DEPTH)
center_fill = s3d.cylinder("center fill", HEX_DIAMETER, PLATE_THICKNESS)
s3d.join(plate, center_fill)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, OUTER_CHAMFER, angle=45)