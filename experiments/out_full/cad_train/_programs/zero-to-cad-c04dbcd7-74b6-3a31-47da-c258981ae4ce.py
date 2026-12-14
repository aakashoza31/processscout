import sand3d as s3d
import math
PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 8
RECESS_MAJOR = 60
RECESS_MINOR = 40
RIB_WIDTH = 8
RIB_HEIGHT = 12
CHAMFER_SIZE = 1
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.ellipse(RECESS_MAJOR, RECESS_MINOR), depth=PLATE_THICKNESS, on=plate.face("top"))
RIB_OFFSET = RECESS_MAJOR / 2 + RIB_WIDTH / 2
RIB_LENGTH = PLATE_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
RIB_CENTER_X = RIB_WIDTH / 2
RIB_CENTER_Y = RIB_OFFSET + RIB_LENGTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=RIB_CENTER_X, y=RIB_CENTER_Y, z=PLATE_THICKNESS)
rib_90 = s3d.transform(s3d.copy(rib), rz=90)
rib_180 = s3d.transform(s3d.copy(rib), rz=180)
rib_270 = s3d.transform(s3d.copy(rib), rz=270)
s3d.join(plate, [rib, rib_90, rib_180, rib_270])