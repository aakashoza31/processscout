import sand3d as s3d
import math

BEAM_LENGTH = 80.0
BEAM_FLANGE_WIDTH = 30.0
BEAM_FLANGE_THICKNESS = 5.0
BEAM_WEB_HEIGHT = 20.0
BEAM_WEB_THICKNESS = 4.0
ARM_TIP_LENGTH = 20.0
ARM_TIP_TAPER_ANGLE = 10.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_ALONG = 30.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 3.0
SLOT_OFFSET = 40.0

flange_center_height = BEAM_WEB_HEIGHT / 2 + BEAM_FLANGE_THICKNESS / 2
slot_cutter_depth = BEAM_WEB_THICKNESS + 2
hole_cutter_length = BEAM_LENGTH + 2
base_radius = BEAM_FLANGE_WIDTH / 2
cutter_extra = 2.0

beam = s3d.at(s3d.box("beam", BEAM_LENGTH, BEAM_FLANGE_WIDTH, BEAM_FLANGE_THICKNESS), x=BEAM_LENGTH / 2 - 47.5, z=flange_center_height - BEAM_FLANGE_THICKNESS / 2 + 15)
web = s3d.at(s3d.box("web", BEAM_LENGTH, BEAM_WEB_THICKNESS, BEAM_WEB_HEIGHT), x=BEAM_LENGTH / 2 - 47.5, z=-BEAM_WEB_HEIGHT / 2 + 15)
s3d.join(beam, web)
bottom_flange = s3d.at(s3d.box("bottom flange", BEAM_LENGTH, BEAM_FLANGE_WIDTH, BEAM_FLANGE_THICKNESS), x=BEAM_LENGTH / 2 - 47.5, z=-flange_center_height - BEAM_FLANGE_THICKNESS / 2 + 15)
s3d.join(beam, bottom_flange)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, slot_cutter_depth, SLOT_HEIGHT), x=SLOT_OFFSET - 47.5, y=-slot_cutter_depth / 2, z=-SLOT_HEIGHT / 2 + 15)
s3d.cut(beam, slot)
hole = s3d.at(s3d.cylinder("hole cutter", HOLE_DIAMETER, hole_cutter_length), x=HOLE_OFFSET_ALONG + hole_cutter_length / 2 - 47.5, y=0, z=15, ry=90)
s3d.cut(beam, hole)
tip = s3d.at(s3d.extrude("tapered tip", s3d.circle(BEAM_FLANGE_WIDTH), ARM_TIP_LENGTH, taper=ARM_TIP_TAPER_ANGLE), x=BEAM_LENGTH - 47.5, z=15)
s3d.join(beam, tip)
chamfer_cutter_depth = CHAMFER_DISTANCE + cutter_extra
chamfer_cutter = s3d.at(s3d.box("tip face cutter", chamfer_cutter_depth, CHAMFER_DISTANCE * 2, CHAMFER_DISTANCE * 2), x=BEAM_LENGTH - chamfer_cutter_depth / 2 - 47.5, z=-CHAMFER_DISTANCE + 15)
s3d.cut(beam, chamfer_cutter)
