import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
PLATE_CORNER_RADIUS = 4.0
CLIP_WIDTH = 6.0
CLIP_LENGTH = 12.0
CLIP_BASE_HEIGHT = 3.0
CLIP_TIP_RADIUS = 1.5
CLIP_THICKNESS = 3.0
CLIP_CHAMFER = 0.5
GRID_COLS = 4
GRID_ROWS = 3
GRID_SPACING_X = 15.0
GRID_SPACING_Y = 15.0
ARC_SEGMENTS = 32
PLATE_CORNER_SEGMENTS = 8
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + CLIP_THICKNESS + 2.0

plate = s3d.extrude("PlateWithClips", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
start_angle = math.degrees(math.atan2(CLIP_TIP_RADIUS, CLIP_WIDTH / 2))
clip_profile = s3d.poly([(0, 0), (CLIP_WIDTH, 0), (CLIP_WIDTH, CLIP_BASE_HEIGHT), s3d.arc(center=(CLIP_WIDTH / 2, CLIP_TIP_RADIUS), r=(CLIP_WIDTH ** 2 / 4 + CLIP_TIP_RADIUS ** 2) ** 0.5, start=start_angle, end=180 - start_angle)])
clip = s3d.extrude("Clip", clip_profile, CLIP_THICKNESS)
s3d.chamfer(clip, CLIP_CHAMFER, edges="top")
clips = s3d.at(clip, on=s3d.grid(GRID_COLS, GRID_ROWS, GRID_SPACING_X, GRID_SPACING_Y), z=PLATE_THICKNESS)
s3d.join(plate, clips)