import sand3d as s3d
import math

OVERALL_LENGTH = 80
PLATE_WIDTH = 30
PLATE_THICKNESS = 12
WALL_THICKNESS = 4
FLANGE_HEIGHT = 6
CHAMFER_DISTANCE = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
HOLE_ROWS = 2
ROW_OFFSET = 7.5
RIB_THICKNESS = 3
RIB_HEIGHT = 10
RIB_SPACING = 20

CHANNEL_LENGTH = OVERALL_LENGTH - 2 * WALL_THICKNESS
CHANNEL_WIDTH = PLATE_WIDTH - 2 * WALL_THICKNESS
CHANNEL_DEPTH = PLATE_THICKNESS - WALL_THICKNESS
NUM_RIBS = int(CHANNEL_LENGTH / RIB_SPACING)
NUM_HOLE_COLUMNS = int(CHANNEL_LENGTH / HOLE_SPACING)

base = s3d.box("parametric_part", OVERALL_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
flange_lower = s3d.extrude("flange_lower", s3d.rect(CHANNEL_LENGTH, PLATE_WIDTH), FLANGE_HEIGHT - CHAMFER_DISTANCE)
flange_lower = s3d.at(flange_lower, z=PLATE_THICKNESS)
flange_bevel = s3d.extrude("flange_bevel", s3d.rect(CHANNEL_LENGTH, PLATE_WIDTH), CHAMFER_DISTANCE, taper=45)
flange_bevel = s3d.at(flange_bevel, z=PLATE_THICKNESS + FLANGE_HEIGHT - CHAMFER_DISTANCE)
s3d.join(base, flange_lower, flange_bevel)

rib = s3d.box("rib", RIB_THICKNESS, CHANNEL_WIDTH, RIB_HEIGHT)
rib_frames = [s3d.Frame((-26, 0, 0)), s3d.Frame((-6, 0, 0)), s3d.Frame((14, 0, 0)), s3d.Frame((34, 0, 0))]
ribs = s3d.at(rib, on=rib_frames, z=PLATE_THICKNESS - RIB_HEIGHT)
s3d.join(base, ribs)

channel = s3d.box("channel_cut", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_DEPTH)
s3d.cut(base, channel)

hole_frames = [s3d.Frame((-36, -10, 0)), s3d.Frame((-16, -10, 0)), s3d.Frame((4, -10, 0)), s3d.Frame((-28.5, 10, 0)), s3d.Frame((-8.5, 10, 0)), s3d.Frame((11.5, 10, 0))]
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)