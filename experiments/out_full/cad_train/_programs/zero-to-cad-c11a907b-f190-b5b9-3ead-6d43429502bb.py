import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
BEVEL_SIZE = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 12.0
HOLE_DIAMETER = 6.0
CORNER_HOLE_OFFSET = 8.0
TOP_EDGE_FILLET = 0.5

plate = s3d.extrude("plate", s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)]), PLATE_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT + PLATE_THICKNESS, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET, PLATE_DEPTH - 2 * CORNER_HOLE_OFFSET))
slot_cutters = s3d.at(s3d.extrude("slot_cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT + PLATE_THICKNESS), z=-PLATE_THICKNESS, on=s3d.grid(1, 2, 0, SLOT_SPACING))
s3d.cut(plate, slot_cutters)
s3d.soften(plate, TOP_EDGE_FILLET, angle=30)
