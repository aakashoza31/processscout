import sand3d as s3d
import math

COVER_WIDTH = 80
COVER_HEIGHT = 70
LOFT_HEIGHT = 30
WALL_THICKNESS = 3
OFFSET = 5
SLOT_WIDTH = 6
SLOT_HEIGHT = 10
SLOT_SPACING_X = 12
SLOT_SPACING_Y = 15
CHAMFER_DIST = 1.0
MOUNTING_HOLE_DIA = 8
MOUNTING_HOLE_SPACING = 30

TAPER_ANGLE = math.degrees(math.atan(OFFSET / LOFT_HEIGHT))
cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), LOFT_HEIGHT, taper=TAPER_ANGLE)
s3d.chamfer(cover, CHAMFER_DIST, angle=30)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS), LOFT_HEIGHT, taper=TAPER_ANGLE), z=-WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.hole(cover, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
slot_frames = s3d.grid(5, 4, SLOT_SPACING_X, SLOT_SPACING_Y, on=s3d.Frame((0, -10, 35), normal=(1, 0, 0), up=(0, 0, 1)))
slots = s3d.at(s3d.box("slot", WALL_THICKNESS * 3, SLOT_WIDTH, SLOT_HEIGHT), x=35, on=slot_frames)
s3d.cut(cover, slots)