import sand3d as s3d

JAW_LENGTH = 80
JAW_WIDTH = 30
JAW_THICKNESS = 6
WEB_WIDTH = 5
FLANGE_WIDTH = 20
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 30
CHAMFER_DIST = 1
RIB_HEIGHT = 3
RIB_THICKNESS = 2
RIB_LENGTH = 60
RIB_ANGLE = 30
NUM_RIBS = 5
RIB_SPACING = (JAW_LENGTH - 20) / (NUM_RIBS - 1)
EDGE_MARGIN = 10

base = s3d.extrude("jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH), JAW_THICKNESS)
web = s3d.at(s3d.extrude("web", s3d.rect(JAW_LENGTH, WEB_WIDTH), JAW_THICKNESS), y=-(JAW_WIDTH / 2 + WEB_WIDTH / 2))
flange = s3d.at(s3d.extrude("flange", s3d.rect(JAW_LENGTH, FLANGE_WIDTH), JAW_THICKNESS), y=-(JAW_WIDTH / 2 + WEB_WIDTH + FLANGE_WIDTH / 2))
s3d.join(base, web, flange)

rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), RIB_HEIGHT), z=JAW_THICKNESS)
rib_frames = s3d.grid(NUM_RIBS, 1, RIB_SPACING, on=s3d.Frame().turn(rz=RIB_ANGLE))
ribs = s3d.at(rib, on=rib_frames, z=JAW_THICKNESS)
s3d.join(base, ribs)

hole_y = -(JAW_WIDTH / 2 + WEB_WIDTH + FLANGE_WIDTH / 2)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=hole_y))