import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 10.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ribs_top = s3d.at(s3d.box("top ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(8, 1, px=RIB_SPACING).move(y=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS))
ribs_bottom = s3d.at(s3d.box("bottom ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(8, 1, px=RIB_SPACING).move(y=-(PLATE_WIDTH / 2 - RIB_WIDTH / 2), z=PLATE_THICKNESS))
ribs_right = s3d.at(s3d.box("right ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 6, py=RIB_SPACING).move(x=PLATE_LENGTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS))
ribs_left = s3d.at(s3d.box("left ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 6, py=RIB_SPACING).move(x=-(PLATE_LENGTH / 2 - RIB_WIDTH / 2), z=PLATE_THICKNESS))
s3d.join(plate, ribs_top, ribs_bottom, ribs_right, ribs_left)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_OFFSET, HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=1.0)