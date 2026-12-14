import sand3d as s3d
PART_LENGTH = 80.0
PART_WIDTH = 50.0
PART_THICKNESS = 12.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 20.0
GROOVE_OUTER_DIA = 30.0
GROOVE_INNER_DIA = 22.0
GROOVE_DEPTH = 4.0
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET_X = 20.0
MOUNT_OFFSET_Y = 15.0
RIB_THK = 4.0
RIB_HGT = 6.0
RIB_OFFSET = 5.0
base = s3d.extrude("Assembly", s3d.rect(PART_WIDTH, PART_LENGTH, chamfer=CHAMFER_SIZE), PART_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT)
s3d.join(base, boss)
groove_outer = s3d.cylinder("GrooveOuter", GROOVE_OUTER_DIA, GROOVE_DEPTH)
groove_inner = s3d.cylinder("GrooveInner", GROOVE_INNER_DIA, GROOVE_DEPTH+0.01)
groove = s3d.cut(groove_outer, groove_inner)
s3d.cut(base, groove)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2*MOUNT_OFFSET_X, 2*MOUNT_OFFSET_Y))
ribs = s3d.at(s3d.box("SideRib", RIB_THK, PART_LENGTH-2*RIB_OFFSET, RIB_HGT), x=-(PART_WIDTH/2-RIB_THK/2), z=PART_THICKNESS/2+RIB_HGT/2)
rib_right = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, rib_right)