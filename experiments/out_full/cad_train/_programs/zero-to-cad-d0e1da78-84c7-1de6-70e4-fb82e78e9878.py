import sand3d as s3d
import math

LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RIB_WIDTH = 2.0
RIB_HEIGHT = 1.5
RIB_COUNT = 6
TRANSDUCER_DIA = 5.0
TRANSDUCER_OFFSET = 30.0
CHAMFER_DIST = 0.2
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0

body = s3d.tube("Tube", OUTER_RADIUS * 2, INNER_RADIUS * 2, LENGTH)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, LENGTH), on=s3d.ring(RIB_COUNT, OUTER_RADIUS + RIB_HEIGHT / 2))
# The ribs in the source are centred at z=0 and overlap the lower half of the tube.
ribs = s3d.at(ribs, z=-LENGTH / 2)
s3d.join(body, ribs)
port = s3d.at(s3d.cylinder("Transducer cutter", TRANSDUCER_DIA, OUTER_RADIUS * 2), x=-OUTER_RADIUS, z=TRANSDUCER_OFFSET, ry=90)
s3d.cut(body, port)
s3d.chamfer(body, CHAMFER_DIST, edges="side", angle=45)
