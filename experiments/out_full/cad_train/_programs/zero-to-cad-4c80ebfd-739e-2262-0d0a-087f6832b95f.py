import sand3d as s3d
import math

CAP_LENGTH = 80
CAP_WIDTH = 50
CAP_THICKNESS = 12
WALL_THICKNESS = 4
DOVETAIL_WIDTH = 30
DOVETAIL_DEPTH = 6
DOVETAIL_ANGLE = 10
THREAD_DIA = 8
THREAD_LENGTH = 6
FILLET_RADIUS = 1
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_SPACING = 15

narrow_width = DOVETAIL_WIDTH - 2 * DOVETAIL_DEPTH * math.tan(math.radians(DOVETAIL_ANGLE))
outer = s3d.extrude("result", s3d.rect(CAP_LENGTH, CAP_WIDTH), CAP_THICKNESS)
s3d.pocket(outer, s3d.rect(CAP_LENGTH - 2 * WALL_THICKNESS, CAP_WIDTH - 2 * WALL_THICKNESS), depth=CAP_THICKNESS)
# End-wall dovetail, drawn in its transverse/height plane.
dovetail = s3d.extrude("dovetail cutter", s3d.poly([(-DOVETAIL_WIDTH / 2, 0), (DOVETAIL_WIDTH / 2, 0), (narrow_width / 2, DOVETAIL_DEPTH), (-narrow_width / 2, DOVETAIL_DEPTH)]), WALL_THICKNESS * 2)
dovetail = s3d.at(dovetail, x=CAP_LENGTH / 2 - WALL_THICKNESS * 2, z=0, ry=90)
s3d.cut(outer, dovetail)
s3d.hole(outer, THREAD_DIA, depth=THREAD_LENGTH + WALL_THICKNESS, on=outer.face("side").turn(ry=180).move(z=CAP_THICKNESS / 2))
s3d.chamfer(outer, FILLET_RADIUS, edges="all")