import sand3d as s3d
import math

COUPLER_LENGTH = 60.0
OUTER_DIA = 30.0
WALL_THICKNESS = 2.0
INNER_DIA = OUTER_DIA - 2 * WALL_THICKNESS
RIB_COUNT = 8
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 1.5
KNURL_COUNT = 20
KNURL_WIDTH = 1.0
KNURL_HEIGHT = 1.0
KNURL_DEPTH = 0.5
SET_SCREW_DIA = 3.0
SET_SCREW_HEAD_DIA = 5.0
SET_SCREW_HEAD_DEPTH = 2.0
SET_SCREW_ANGLE = 45.0

body = s3d.cylinder("Coupler", OUTER_DIA, COUPLER_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", INNER_DIA, COUPLER_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), on=s3d.ring(RIB_COUNT, INNER_DIA / 2))
s3d.join(body, ribs)
knurls = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_HEIGHT, KNURL_DEPTH), on=s3d.ring(KNURL_COUNT, OUTER_DIA / 2))
s3d.join(body, knurls)
hole_x = (OUTER_DIA / 2 - WALL_THICKNESS / 2) * math.cos(math.radians(SET_SCREW_ANGLE))
hole_y = (OUTER_DIA / 2 - WALL_THICKNESS / 2) * math.sin(math.radians(SET_SCREW_ANGLE))
s3d.hole(body, SET_SCREW_DIA, on=(hole_x, hole_y), depth=COUPLER_LENGTH + WALL_THICKNESS)
s3d.hole(body, SET_SCREW_DIA, on=(hole_x, hole_y), depth=SET_SCREW_HEAD_DEPTH, csk=(SET_SCREW_HEAD_DIA, 90))