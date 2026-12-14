import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 8.0
PLATE_THICKNESS = 5.0
BOSS_HEIGHT = 8.0
BOSS_DIAMETER = 15.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_PATTERN_DIAMETER = 60.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
boss = s3d.at(s3d.extrude("Hexagonal boss", s3d.polygon(6, BOSS_DIAMETER), BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
s3d.hole(plate, INNER_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT)
groove_outer = OUTER_DIAMETER / 2 - GROOVE_OFFSET
groove_inner = groove_outer - GROOVE_WIDTH
outer_tool = s3d.at(s3d.cylinder("Groove cutter", groove_outer * 2, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
inner_tool = s3d.at(s3d.cylinder("Groove keep", groove_inner * 2, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(outer_tool, inner_tool)
s3d.cut(plate, outer_tool)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_PATTERN_DIAMETER / 2))