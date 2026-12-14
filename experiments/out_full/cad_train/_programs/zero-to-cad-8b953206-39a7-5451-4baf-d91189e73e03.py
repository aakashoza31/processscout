import sand3d as s3d
FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 8.0
CENTRAL_RIB_WIDTH = 30.0
CENTRAL_RIB_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOTS_PER_SIDE = 4
SLOT_SPACING = 12.0
CHAMFER_DISTANCE = 1.0

half = FLANGE_SIZE / 2
corner = half - MOUNT_HOLE_OFFSET
slot_depth = FLANGE_THICKNESS + CHAMFER_DISTANCE
positions = [-18, -6, 6, 18]
base = s3d.extrude("Flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE, chamfer=CHAMFER_DISTANCE), FLANGE_THICKNESS)
rib = s3d.at(s3d.extrude("Central_Rib", s3d.rect(CENTRAL_RIB_WIDTH, CENTRAL_RIB_WIDTH, chamfer=CHAMFER_DISTANCE), CENTRAL_RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-corner, -corner), (corner, -corner), (corner, corner), (-corner, corner)])
cut_x = s3d.box("X slot cutters", slot_depth, SLOT_WIDTH, SLOT_LENGTH)
s3d.cut(base, s3d.at(cut_x, on=s3d.grid(1, SLOTS_PER_SIDE, 0, SLOT_SPACING).move(x=half-slot_depth/2, z=-11)))
cut_x = s3d.box("opposite X slot cutters", slot_depth, SLOT_WIDTH, SLOT_LENGTH)
s3d.cut(base, s3d.at(cut_x, on=s3d.grid(1, SLOTS_PER_SIDE, 0, SLOT_SPACING).move(x=-half+slot_depth/2, z=-11)))
cut_y = s3d.box("Y slot cutters", SLOT_WIDTH, slot_depth, SLOT_LENGTH)
s3d.cut(base, s3d.at(cut_y, on=s3d.grid(SLOTS_PER_SIDE, 1, SLOT_SPACING, 0).move(y=half-slot_depth/2, z=-11)))
cut_y = s3d.box("opposite Y slot cutters", SLOT_WIDTH, slot_depth, SLOT_LENGTH)
s3d.cut(base, s3d.at(cut_y, on=s3d.grid(SLOTS_PER_SIDE, 1, SLOT_SPACING, 0).move(y=-half+slot_depth/2, z=-11)))