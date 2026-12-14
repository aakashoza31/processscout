import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
THICKNESS_FRONT = 12.0
THICKNESS_BACK = 6.0
HOLE_DIA = 6.0
CHAMFER_DIST = 1.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_WIDTH = JAW_WIDTH * 0.2
TAB_LENGTH = 15.0
TAB_THICKNESS = THICKNESS_FRONT
SLOT_WIDTH = 4.0
SLOT_LENGTH = 8.0
FILLET_RADIUS = 0.5

jaw = s3d.extrude("Jaw", s3d.poly([(-JAW_LENGTH / 2, 0), (JAW_LENGTH / 2, 0), (JAW_LENGTH / 2, THICKNESS_BACK), (-JAW_LENGTH / 2, THICKNESS_FRONT)]), JAW_WIDTH)
jaw = s3d.at(jaw, rx=90, y=JAW_WIDTH / 4)
s3d.chamfer(jaw, CHAMFER_DIST, edges="all")
hole_frames = [s3d.Frame((-JAW_LENGTH / 4, -JAW_WIDTH / 4, THICKNESS_FRONT * 5 / 6), normal=(0, 1, 0)), s3d.Frame((0, -JAW_WIDTH / 4, THICKNESS_FRONT * 3 / 4), normal=(0, 1, 0)), s3d.Frame((JAW_LENGTH / 4, -JAW_WIDTH / 4, THICKNESS_BACK * 2 / 3), normal=(0, 1, 0))]
s3d.hole(jaw, HOLE_DIA, on=hole_frames)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=0, y=-JAW_WIDTH / 2, z=THICKNESS_BACK / 2)
ribs = s3d.at(ribs, on=s3d.grid(2, 1, JAW_LENGTH / 3))
s3d.join(jaw, ribs)
tab = s3d.at(s3d.box("Tab", TAB_LENGTH, JAW_WIDTH / 2, TAB_THICKNESS), x=0, y=JAW_WIDTH / 2, z=THICKNESS_FRONT / 2)
s3d.join(jaw, tab)
s3d.cut(jaw, s3d.at(s3d.box("Slot", SLOT_LENGTH, JAW_WIDTH / 2 + 1, SLOT_WIDTH), x=0, y=JAW_WIDTH / 2, z=THICKNESS_FRONT / 2))
