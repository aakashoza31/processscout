import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 8.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
HOLE_MARGIN = 10.0
RIB_WIDTH = 20.0
RIB_LENGTH = 40.0
RIB_THICKNESS = 1.5
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = 4.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 5.0

cover_profile = s3d.poly([(-COVER_LENGTH / 2, -COVER_WIDTH / 2), (COVER_LENGTH / 2 - 5, -COVER_WIDTH / 2), (COVER_LENGTH / 2 - 5, -COVER_WIDTH / 2 + 5), (COVER_LENGTH / 2, -COVER_WIDTH / 2 + 5), (COVER_LENGTH / 2, COVER_WIDTH / 2), (-COVER_LENGTH / 2, COVER_WIDTH / 2)])
cover = s3d.extrude("Cover", cover_profile, COVER_THICKNESS)
hole_count_x = int((COVER_LENGTH - 2 * HOLE_MARGIN) // HOLE_SPACING_X)
hole_count_y = int((COVER_WIDTH - 2 * HOLE_MARGIN) // HOLE_SPACING_Y)
holes = s3d.grid(hole_count_x, hole_count_y, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-HOLE_SPACING_X / 2, y=-COVER_WIDTH / 2 + HOLE_MARGIN + HOLE_SPACING_Y)
s3d.hole(cover, HOLE_DIAMETER, on=holes)
rib = s3d.at(s3d.box("InteriorRib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(cover, rib)
tab_center_x = -COVER_LENGTH / 2 - TAB_THICKNESS
tab = s3d.at(s3d.box("MountingTab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=tab_center_x, z=0)
s3d.join(cover, tab)
tab_holes = s3d.grid(1, 2, 0, 2 * MOUNT_HOLE_OFFSET).move(x=tab_center_x - TAB_THICKNESS / 2, y=-MOUNT_HOLE_OFFSET)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=tab_holes)
s3d.chamfer(cover, CHAMFER_SIZE, angle=45)
s3d.transform(cover, x=3, z=RIB_THICKNESS)