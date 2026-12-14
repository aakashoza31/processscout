import sand3d as s3d

BLOCK_SIZE = 80.0
BLOCK_THICKNESS = 15.0
CORNER_FILLET_RADIUS = 4.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 10.0
HOLE_CLEARANCE_DIA = 4.5
HOLE_EDGE_OFFSET = 10.0
CHAMFER_LEN = 1.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RECESS_DEPTH = 5.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 15.0
FRAME_THICKNESS = 5.0

assembly = s3d.extrude("base", s3d.rect(BLOCK_SIZE, BLOCK_SIZE, r=CORNER_FILLET_RADIUS), BLOCK_THICKNESS)
frame = s3d.at(s3d.extrude("boss frame", s3d.rect(BOSS_SIZE, BOSS_SIZE, chamfer=CHAMFER_LEN), RECESS_DEPTH - 0.5), z=BLOCK_THICKNESS)
s3d.join(assembly, frame)
s3d.pocket(assembly, s3d.rect(BOSS_SIZE - 2 * FRAME_THICKNESS, BOSS_SIZE - 2 * FRAME_THICKNESS), depth=RECESS_DEPTH, on=assembly.face("top"))
s3d.pocket(assembly, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=RECESS_DEPTH, on=[s3d.Frame((x, y, BLOCK_THICKNESS + RECESS_DEPTH - 0.5)) for x, y in ((-10,-10),(-10,5),(5,-10),(5,5))])
half = BLOCK_SIZE / 2 - HOLE_EDGE_OFFSET
s3d.hole(assembly, HOLE_CLEARANCE_DIA, on=[s3d.Frame((x, y, BLOCK_THICKNESS)) for x, y in ((half,half),(-half,half),(half,-half),(-half,-half),(half,0),(-half,0),(0,half),(0,-half))])