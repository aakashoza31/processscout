import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
PLATE_THICKNESS = 4.0
RIM_WIDTH = 6.0
VENT_SPACING_X = 8.0
VENT_SPACING_Y = 8.0
VENT_HOLE_DIAMETER = 3.0
VENT_GRID_OFFSET = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 0.6
RIB_HEIGHT = 1.2

vent_area_width = COVER_WIDTH - 2 * VENT_GRID_OFFSET
vent_area_height = COVER_HEIGHT - 2 * VENT_GRID_OFFSET
cols = int(vent_area_width // VENT_SPACING_X)
rows = int(vent_area_height // VENT_SPACING_Y)
cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), PLATE_THICKNESS, both=True)
rim = s3d.at(s3d.extrude("rim", s3d.rect(COVER_WIDTH, COVER_HEIGHT), RIM_WIDTH), z=-PLATE_THICKNESS/2-RIM_WIDTH/2)
cover = s3d.join(cover, rim)
inner = s3d.at(s3d.extrude("inner", s3d.rect(COVER_WIDTH-2*RIM_WIDTH, COVER_HEIGHT-2*RIM_WIDTH), RIM_WIDTH+0.2), z=-PLATE_THICKNESS/2-RIM_WIDTH/2)
cover = s3d.cut(cover, inner)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=[(-COVER_WIDTH/2+MOUNT_HOLE_OFFSET, -COVER_HEIGHT/2+MOUNT_HOLE_OFFSET), (-COVER_WIDTH/2+MOUNT_HOLE_OFFSET, COVER_HEIGHT/2-MOUNT_HOLE_OFFSET), (COVER_WIDTH/2-MOUNT_HOLE_OFFSET, -COVER_HEIGHT/2+MOUNT_HOLE_OFFSET), (COVER_WIDTH/2-MOUNT_HOLE_OFFSET, COVER_HEIGHT/2-MOUNT_HOLE_OFFSET)])
s3d.hole(cover, VENT_HOLE_DIAMETER, on=s3d.grid(cols, rows, VENT_SPACING_X))
horizontal = s3d.at(s3d.extrude("horizontal rib", s3d.rect(vent_area_width, RIB_THICKNESS), RIB_HEIGHT), z=PLATE_THICKNESS/2)
horizontal = s3d.at(horizontal, on=s3d.grid(1, rows+1, VENT_SPACING_Y, 0, -vent_area_height/2))
vertical = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_THICKNESS, vent_area_height), RIB_HEIGHT), z=PLATE_THICKNESS/2)
vertical = s3d.at(vertical, on=s3d.grid(cols+1, 1, VENT_SPACING_X, -vent_area_width/2, 0))
s3d.join(cover, horizontal, vertical)
s3d.transform(cover, z=6)