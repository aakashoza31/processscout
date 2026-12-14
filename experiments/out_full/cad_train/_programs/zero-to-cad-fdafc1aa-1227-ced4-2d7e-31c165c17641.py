import sand3d as s3d
import math

TOTAL_DIAMETER = 80.0
COVER_HEIGHT = 20.0
WALL_THICKNESS = 5.0
FLANGE_HEIGHT = 5.0
FLANGE_THICKNESS = 3.0
KNURL_PITCH = 8.0
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 2.0
KNURL_DEPTH = 0.8
HOLE_DIAMETER = 4.0
CSK_DIAMETER = 6.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 20.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.5

outer_radius = TOTAL_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
body_height = COVER_HEIGHT + FLANGE_HEIGHT
knurl_count = int(math.floor((2 * math.pi * outer_radius) / KNURL_PITCH))
knurl_radius = outer_radius - KNURL_DEPTH / 2.0

cover = s3d.cylinder("Cover", TOTAL_DIAMETER + 2 * FLANGE_THICKNESS, body_height)
cavity = s3d.cylinder("Cavity", 2 * inner_radius, COVER_HEIGHT)
s3d.cut(cover, cavity)
tab = s3d.box("Tab", outer_radius * 0.6, WALL_THICKNESS * 2.0, COVER_HEIGHT)
s3d.join(cover, s3d.at(tab, y=outer_radius - WALL_THICKNESS / 2.0))
knurl_tool = s3d.box("Knurl pockets", KNURL_WIDTH, KNURL_HEIGHT, KNURL_DEPTH)
knurl_frames = s3d.ring(knurl_count, knurl_radius).move(z=body_height - KNURL_DEPTH)
s3d.cut(cover, s3d.at(knurl_tool, on=knurl_frames))
top = cover.face("top")
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=top), depth=COVER_HEIGHT, csk=(CSK_DIAMETER, COUNTERSINK_ANGLE))