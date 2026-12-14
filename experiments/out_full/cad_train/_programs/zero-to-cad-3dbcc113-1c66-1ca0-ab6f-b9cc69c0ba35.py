import sand3d as s3d
import math

BEND_RADIUS = 30.0
PIPE_RADIUS = 10.0
WALL_THICKNESS_START = 5.0
TAPER_AMOUNT = 3.0
WALL_THICKNESS_END = WALL_THICKNESS_START - TAPER_AMOUNT
PROFILE_HEIGHT = (math.pi / 2) * BEND_RADIUS
EXIT_FILLET = 2.0
INLET_HOLE_DIA = 8.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 4.0
SECONDARY_POCKET_OFFSET = 20.0
SECONDARY_POCKET_W = 4.0
SECONDARY_POCKET_H = 3.0
SECONDARY_POCKET_D = 2.0

INNER_X = BEND_RADIUS - PIPE_RADIUS
OUTER_X_START = BEND_RADIUS + PIPE_RADIUS + WALL_THICKNESS_START
OUTER_X_END = BEND_RADIUS + PIPE_RADIUS + WALL_THICKNESS_END
CENTROID_RADIUS = (4 * math.sin(math.pi / 4) / (3 * (math.pi / 2))) * ((OUTER_X_START**3 - INNER_X**3) / (OUTER_X_START**2 - INNER_X**2))
FACE_X = CENTROID_RADIUS * math.cos(math.pi / 4) - 22.5
FACE_Y = CENTROID_RADIUS * math.sin(math.pi / 4) - 22.5

bottom = s3d.poly([s3d.arc(r=OUTER_X_START, start=0, end=90), (0, OUTER_X_START), (0, INNER_X), s3d.arc(r=INNER_X, start=90, end=0), (INNER_X, 0)])
top = s3d.poly([s3d.arc(r=OUTER_X_END, start=0, end=90), (0, OUTER_X_END), (0, INNER_X), s3d.arc(r=INNER_X, start=90, end=0), (INNER_X, 0)])
elbow = s3d.loft("Elbow", s3d.at(bottom, x=-22.5, y=-22.5), s3d.at(top, x=-22.5, y=-22.5, z=PROFILE_HEIGHT))
cut_frame = s3d.Frame((FACE_X, FACE_Y, 0))
s3d.hole(elbow, INLET_HOLE_DIA, on=cut_frame, depth=PROFILE_HEIGHT)
s3d.pocket(elbow, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=cut_frame)
s3d.pocket(elbow, s3d.rect(SECONDARY_POCKET_W, SECONDARY_POCKET_H), depth=SECONDARY_POCKET_D, on=cut_frame.move(x=SECONDARY_POCKET_OFFSET))