import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
COVER_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET_X = 15.0
MOUNT_HOLE_OFFSET_Y = 12.0
ENGRAVE_DEPTH = 0.3
ENGRAVE_SPACING = 8.0
ENGRAVE_LINE_WIDTH = 0.8

cover = s3d.extrude("cover", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, chamfer=CHAMFER_SIZE), COVER_THICKNESS)
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, OVERALL_WIDTH - 2 * MOUNT_HOLE_OFFSET_X, OVERALL_HEIGHT - 2 * MOUNT_HOLE_OFFSET_Y))
rib = s3d.extrude("raised panel", s3d.rect(OVERALL_WIDTH - 2 * RIB_THICKNESS, OVERALL_HEIGHT - 2 * RIB_THICKNESS, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, z=COVER_THICKNESS)
cover = s3d.join(cover, rib)
engrave_area_width = OVERALL_WIDTH - 4 * RIB_THICKNESS
engrave_area_height = OVERALL_HEIGHT - 4 * RIB_THICKNESS
num_x = int(engrave_area_width // ENGRAVE_SPACING)
num_y = int(engrave_area_height // ENGRAVE_SPACING)
engraving = s3d.extrude("engraving", s3d.rect(ENGRAVE_LINE_WIDTH, ENGRAVE_LINE_WIDTH), ENGRAVE_DEPTH * 2)
engraving = s3d.at(engraving, z=COVER_THICKNESS + RIB_HEIGHT - ENGRAVE_DEPTH)
cover = s3d.cut(cover, s3d.at(engraving, on=s3d.grid(num_x, num_y, ENGRAVE_SPACING, ENGRAVE_SPACING).move(y=-ENGRAVE_SPACING / 4)))