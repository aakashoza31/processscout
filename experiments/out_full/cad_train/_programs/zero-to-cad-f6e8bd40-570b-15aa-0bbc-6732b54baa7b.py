import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 4.0
PLATE_CORNER_RADIUS = 5.0
CLIP_THICKNESS = 2.0
CLIP_WIDTH = 30.0
CLIP_LENGTH = 25.0
CLIP_BEND_ANGLE = 100.0
RIB_COUNT = 4
RIB_SPACING = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
HOLE_DIA = 8.0
HOLE_OFFSET_Y = 12.0
HOLE_CENTER_X = -20.0
EDGE_CHAMFER = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING), y=0, z=-RIB_THICKNESS + 0.1)
s3d.join(plate, ribs)
clip_center_x = PLATE_WIDTH / 2 - CLIP_THICKNESS / 2 + math.cos(math.radians(CLIP_BEND_ANGLE)) * (-CLIP_THICKNESS / 2) + math.sin(math.radians(CLIP_BEND_ANGLE)) * (PLATE_THICKNESS - CLIP_THICKNESS / 2 + CLIP_LENGTH / 2)
clip_center_z = PLATE_THICKNESS + math.sin(math.radians(CLIP_BEND_ANGLE)) * (CLIP_THICKNESS / 2) + math.cos(math.radians(CLIP_BEND_ANGLE)) * (PLATE_THICKNESS - CLIP_THICKNESS / 2 + CLIP_LENGTH / 2)
clip = s3d.extrude("clip", s3d.rect(CLIP_THICKNESS, CLIP_WIDTH), CLIP_LENGTH, both=True)
clip = s3d.at(clip, x=clip_center_x, z=clip_center_z, ry=CLIP_BEND_ANGLE)
s3d.join(plate, clip)
s3d.hole(plate, HOLE_DIA, on=[(-HOLE_CENTER_X, -HOLE_OFFSET_Y), (2 * HOLE_CENTER_X, 0)])
s3d.chamfer(plate, EDGE_CHAMFER, angle=45.0)