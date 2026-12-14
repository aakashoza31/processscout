import sand3d as s3d
import math

BODY_DIAMETER = 60
BODY_LENGTH = 80
WALL_THICKNESS = 5
FLANGE_DIAMETER = 80
FLANGE_THICKNESS = 10
PORT_DIAMETER = 20
PORT_OFFSET_ALONG_Z = 30
DIAPH_CAV_DIA = 30
DIAPH_CAV_DEPTH = 15
MOUNT_HOLE_DIA = 8
MOUNT_HOLE_SPACING = 60
FILLET_RADIUS = 2
RIB_DIAMETER = 10
RIB_OFFSET = 20

body = s3d.cylinder("body", BODY_DIAMETER, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
s3d.pocket(body, s3d.circle(DIAPH_CAV_DIA), depth=DIAPH_CAV_DEPTH, on=body.face("top"))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
bottom_cut_top = (BODY_LENGTH - 2 * RIB_OFFSET) - (FLANGE_THICKNESS + BODY_LENGTH / 2 - RIB_OFFSET)
bottom_cut_depth = (BODY_LENGTH - 2 * RIB_OFFSET) - bottom_cut_top + FILLET_RADIUS * 2
bottom_cutter = s3d.at(s3d.cylinder("bottom axial cutter", RIB_DIAMETER, bottom_cut_depth), z=bottom_cut_top - bottom_cut_depth)
s3d.cut(body, bottom_cutter)
s3d.chamfer(body, FILLET_RADIUS, angle=30)