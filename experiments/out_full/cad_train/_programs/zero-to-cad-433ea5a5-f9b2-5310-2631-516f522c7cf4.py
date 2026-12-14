import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
CHAMFER_DISTANCE = 2.0
APERTURE_WIDTH = 40.0
APERTURE_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = PLATE_THICKNESS - 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 12.0
RIB_COUNT = 3
TAB_LENGTH = 10.0
TAB_THICKNESS = 3.0
TAB_HOLE_DIAMETER = 4.0
LINK_RADIUS = PLATE_WIDTH / 2.0
base = s3d.at(s3d.extrude("base_plate", s3d.slot(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
s3d.cut(base, s3d.at(s3d.extrude("aperture_tool", s3d.rect(APERTURE_WIDTH, APERTURE_HEIGHT), PLATE_THICKNESS + 2.0), z=RIB_HEIGHT - 1.0))
s3d.hole(base, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(3, 1, PLATE_LENGTH / 3.0).move(z=RIB_HEIGHT + PLATE_THICKNESS))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=0)
s3d.join(base, ribs)
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, PLATE_WIDTH), TAB_THICKNESS)
s3d.hole(tab, TAB_HOLE_DIAMETER)
tabs = s3d.at(tab, on=s3d.grid(2, 1, PLATE_LENGTH - LINK_RADIUS))
s3d.at(tabs, z=RIB_HEIGHT)
s3d.join(base, tabs)