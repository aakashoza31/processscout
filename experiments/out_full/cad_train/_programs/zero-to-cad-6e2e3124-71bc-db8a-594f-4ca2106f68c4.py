import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 45.0
BLOCK_THICKNESS = 12.0
CYLINDER_DIAMETER = 20.0
CYLINDER_HEIGHT = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 4.0
HOLE_OFFSET = 15.0
FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 0.8
OVERLAP = 0.6

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
outer_rib = s3d.extrude("Peripheral rib outer", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT, on=s3d.Frame((0, 0, BLOCK_THICKNESS - OVERLAP)))
inner_tool = s3d.extrude("Peripheral rib opening", s3d.rect(BLOCK_LENGTH - 2 * RIB_WIDTH, BLOCK_WIDTH - 2 * RIB_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT, on=s3d.Frame((0, 0, BLOCK_THICKNESS - OVERLAP)))
rib = s3d.cut(outer_rib, inner_tool)
s3d.join(base, rib)
boss = s3d.extrude("Central cylinder", s3d.circle(CYLINDER_DIAMETER), CYLINDER_HEIGHT, on=s3d.Frame((0, 0, BLOCK_THICKNESS)))
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top", angle=45)
s3d.join(base, boss)