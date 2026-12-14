import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 80
PLATE_THICKNESS = 2
BEARING_RADIUS = 15
RIB_HEIGHT = 3
RIB_WIDTH = 5
RIB_SPACING = 10
CORNER_HOLE_DIA = 5
CORNER_HOLE_OFFSET = 10
TAB_LENGTH = 20
TAB_WIDTH = 10
CHAMFER_SIZE = 0.5

base = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=4)
ribs = s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
rib_frames = s3d.grid(7, 1, RIB_SPACING).move(y=PLATE_WIDTH / 2, z=PLATE_THICKNESS + RIB_HEIGHT)
rib_frames += s3d.grid(7, 1, RIB_SPACING).move(y=-PLATE_WIDTH / 2, z=PLATE_THICKNESS + RIB_HEIGHT)
rib_frames += s3d.grid(1, 7, 0, RIB_SPACING).move(x=-PLATE_LENGTH / 2, z=PLATE_THICKNESS + RIB_HEIGHT)
rib_frames += s3d.grid(1, 7, 0, RIB_SPACING).move(x=PLATE_LENGTH / 2, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(base, s3d.at(ribs, on=rib_frames))
tab = s3d.box("MountingTab", PLATE_THICKNESS, TAB_LENGTH, TAB_WIDTH)
s3d.join(base, s3d.at(tab, x=PLATE_LENGTH / 2 + PLATE_THICKNESS / 2))
s3d.hole(base, BEARING_RADIUS * 2, on=s3d.Frame((0, 0, 6)), depth=PLATE_THICKNESS)
s3d.hole(base, CORNER_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET).move(z=6), depth=PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=1)